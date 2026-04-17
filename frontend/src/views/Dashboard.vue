<template>
  <div class="dashboard-layout">
    <!-- Sidebar -->
    <div class="sidebar">
      <div class="logo">
        <h2>QuantCloud</h2>
      </div>
      
      <el-menu
        :default-active="activeMenu"
        background-color="#304156"
        text-color="#bfcbd9"
        active-text-color="#409EFF"
        router
      >
        <el-menu-item index="/">
          <el-icon><House /></el-icon>
          <span>首页</span>
        </el-menu-item>
        <el-menu-item index="/market">
          <el-icon><TrendCharts /></el-icon>
          <span>行情中心</span>
        </el-menu-item>
        <el-menu-item index="/strategies">
          <el-icon><Setting /></el-icon>
          <span>策略研发</span>
        </el-menu-item>
        <el-menu-item index="/backtest">
          <el-icon><DataAnalysis /></el-icon>
          <span>策略回测</span>
        </el-menu-item>
        <el-menu-item index="/trading">
          <el-icon><ShoppingCart /></el-icon>
          <span>交易管理</span>
        </el-menu-item>
      </el-menu>
      
      <div class="user-info">
        <el-dropdown @command="handleCommand">
          <span class="user-name">
            <el-icon><User /></el-icon>
            {{ authStore.user?.username || '用户' }}
          </span>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item command="logout">退出登录</el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>
      </div>
    </div>
    
    <!-- Main Content -->
    <div class="main-content">
      <div class="content-header">
        <h1>仪表盘</h1>
        <el-button type="primary" @click="refreshData">
          <el-icon><Refresh /></el-icon>
          刷新
        </el-button>
      </div>
      
      <div class="content-body">
        <!-- Portfolio Summary -->
        <el-row :gutter="20">
          <el-col :span="6">
            <el-card class="stat-card">
              <div class="stat-label">总资产</div>
              <div class="stat-value">¥{{ portfolio.total_asset?.toLocaleString('zh-CN', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) || '0.00' }}</div>
            </el-card>
          </el-col>
          <el-col :span="6">
            <el-card class="stat-card">
              <div class="stat-label">可用资金</div>
              <div class="stat-value">¥{{ portfolio.available_cash?.toLocaleString('zh-CN', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) || '0.00' }}</div>
            </el-card>
          </el-col>
          <el-col :span="6">
            <el-card class="stat-card">
              <div class="stat-label">持仓市值</div>
              <div class="stat-value">¥{{ portfolio.total_market_value?.toLocaleString('zh-CN', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) || '0.00' }}</div>
            </el-card>
          </el-col>
          <el-col :span="6">
            <el-card class="stat-card">
              <div class="stat-label">浮动盈亏</div>
              <div :class="['stat-value', portfolio.total_unrealized_pnl >= 0 ? 'profit' : 'loss']">
                {{ portfolio.total_unrealized_pnl >= 0 ? '+' : '' }}¥{{ portfolio.total_unrealized_pnl?.toLocaleString('zh-CN', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) || '0.00' }}
              </div>
            </el-card>
          </el-col>
        </el-row>
        
        <!-- Quick Actions -->
        <el-card class="mt-20">
          <template #header>
            <div class="card-header">
              <span>快捷操作</span>
            </div>
          </template>
          <el-row :gutter="20">
            <el-col :span="6">
              <el-button type="primary" @click="$router.push('/trading')" style="width: 100%">
                <el-icon><Plus /></el-icon>
                买入
              </el-button>
            </el-col>
            <el-col :span="6">
              <el-button type="success" @click="$router.push('/trading')" style="width: 100%">
                <el-icon><Minus /></el-icon>
                卖出
              </el-button>
            </el-col>
            <el-col :span="6">
              <el-button type="warning" @click="$router.push('/strategies')" style="width: 100%">
                <el-icon><Edit /></el-icon>
                创建策略
              </el-button>
            </el-col>
            <el-col :span="6">
              <el-button type="info" @click="$router.push('/backtest')" style="width: 100%">
                <el-icon><DataLine /></el-icon>
                策略回测
              </el-button>
            </el-col>
          </el-row>
        </el-card>
        
        <!-- Welcome Message -->
        <el-card class="mt-20">
          <template #header>
            <div class="card-header">
              <span>欢迎使用 QuantCloud</span>
            </div>
          </template>
          <div class="welcome-content">
            <p>QuantCloud 是一款对标恒生 Ptrade 的一站式量化交易平台。</p>
            <p style="margin-top: 10px; color: #666;">
              当前为 MVP 版本，支持：行情展示、策略模板、基础回测、模拟交易
            </p>
            <el-steps :active="1" finish-status="success" style="margin-top: 20px">
              <el-step title="注册登录" description="完成" />
              <el-step title="查看行情" description="进行中" />
              <el-step title="创建策略" />
              <el-step title="回测验证" />
              <el-step title="模拟交易" />
            </el-steps>
          </div>
        </el-card>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { useRoute } from 'vue-router'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import api from '@/api'
import { ElMessage } from 'element-plus'

const route = useRoute()
const router = useRouter()
const authStore = useAuthStore()

const activeMenu = computed(() => route.path)

const portfolio = reactive({
  total_asset: 1000000,
  available_cash: 1000000,
  total_market_value: 0,
  total_unrealized_pnl: 0
})

const refreshData = async () => {
  try {
    const response = await api.get('/users/portfolio')
    Object.assign(portfolio, response.data)
    ElMessage.success('数据已刷新')
  } catch (error) {
    ElMessage.error('刷新失败')
  }
}

const handleCommand = (command) => {
  if (command === 'logout') {
    authStore.logout()
    router.push('/login')
    ElMessage.success('已退出登录')
  }
}

onMounted(() => {
  refreshData()
})
</script>

<style scoped>
.dashboard-layout {
  display: flex;
  min-height: 100vh;
}

.sidebar {
  width: 220px;
  background-color: #304156;
  display: flex;
  flex-direction: column;
}

.logo {
  padding: 20px;
  text-align: center;
  border-bottom: 1px solid #3d4a5a;
}

.logo h2 {
  color: white;
  font-size: 20px;
  margin: 0;
}

.user-info {
  margin-top: auto;
  padding: 20px;
  border-top: 1px solid #3d4a5a;
}

.user-name {
  color: #bfcbd9;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 8px;
}

.user-name:hover {
  color: white;
}

.main-content {
  flex: 1;
  background-color: #f5f7fa;
  overflow-y: auto;
}

.content-header {
  padding: 20px 30px;
  background: white;
  border-bottom: 1px solid #e6e6e6;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.content-header h1 {
  font-size: 20px;
  color: #333;
  margin: 0;
}

.content-body {
  padding: 20px 30px;
}

.stat-card {
  margin-bottom: 20px;
}

.stat-label {
  font-size: 14px;
  color: #666;
  margin-bottom: 10px;
}

.stat-value {
  font-size: 24px;
  font-weight: bold;
  color: #333;
}

.stat-value.profit {
  color: #f56c6c;
}

.stat-value.loss {
  color: #67c23a;
}

.mt-20 {
  margin-top: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.welcome-content p {
  color: #666;
  line-height: 1.6;
}
</style>
