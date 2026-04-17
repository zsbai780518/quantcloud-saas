<template>
  <div class="backtest-layout">
    <div class="content-header">
      <h1>策略回测</h1>
      <el-button type="primary" @click="showRunDialog">
        <el-icon><VideoPlay /></el-icon>
        运行回测
      </el-button>
    </div>
    
    <div class="content-body">
      <!-- Backtest Results -->
      <el-card>
        <template #header>
          <div class="card-header">
            <span>回测记录</span>
            <el-button type="primary" size="small" @click="loadBacktests">
              <el-icon><Refresh /></el-icon>
              刷新
            </el-button>
          </div>
        </template>
        
        <el-table :data="backtests" stripe style="width: 100%" v-loading="loading">
          <el-table-column prop="name" label="回测名称" width="200" />
          <el-table-column prop="start_date" label="开始日期" width="120" />
          <el-table-column prop="end_date" label="结束日期" width="120" />
          <el-table-column label="初始资金" width="120">
            <template #default="{ row }">
              ¥{{ (row.initial_capital / 10000).toFixed(0) }}万
            </template>
          </el-table-column>
          <el-table-column label="总收益" width="100">
            <template #default="{ row }">
              <span :class="row.total_return >= 0 ? 'profit' : 'loss'">
                {{ row.total_return >= 0 ? '+' : '' }}{{ row.total_return?.toFixed(2) || '0.00' }}%
              </span>
            </template>
          </el-table-column>
          <el-table-column label="年化收益" width="100">
            <template #default="{ row }">
              <span :class="row.annual_return >= 0 ? 'profit' : 'loss'">
                {{ row.annual_return >= 0 ? '+' : '' }}{{ row.annual_return?.toFixed(2) || '0.00' }}%
              </span>
            </template>
          </el-table-column>
          <el-table-column label="夏普比率" width="100">
            <template #default="{ row }">
              {{ row.sharpe_ratio?.toFixed(2) || '0.00' }}
            </template>
          </el-table-column>
          <el-table-column label="最大回撤" width="100">
            <template #default="{ row }">
              <span class="loss">{{ row.max_drawdown?.toFixed(2) || '0.00' }}%</span>
            </template>
          </el-table-column>
          <el-table-column label="状态" width="100">
            <template #default="{ row }">
              <el-tag :type="getStatusType(row.status)" size="small">
                {{ getStatusText(row.status) }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作" width="150" fixed="right">
            <template #default="{ row }">
              <el-button type="primary" size="small" @click="viewDetail(row)">
                详情
              </el-button>
              <el-button type="danger" size="small" @click="deleteBacktest(row)">
                删除
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-card>
    </div>
    
    <!-- Run Backtest Dialog -->
    <el-dialog v-model="runVisible" title="运行回测" width="600px">
      <el-form :model="backtestForm" label-width="100px">
        <el-form-item label="回测名称">
          <el-input v-model="backtestForm.name" placeholder="输入回测名称" />
        </el-form-item>
        <el-form-item label="策略">
          <el-select v-model="backtestForm.strategy_id" placeholder="选择策略" style="width: 100%">
            <el-option
              v-for="strategy in strategies"
              :key="strategy.id"
              :label="strategy.name"
              :value="strategy.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="开始日期">
          <el-date-picker
            v-model="backtestForm.start_date"
            type="date"
            placeholder="选择开始日期"
            format="YYYY-MM-DD"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="结束日期">
          <el-date-picker
            v-model="backtestForm.end_date"
            type="date"
            placeholder="选择结束日期"
            format="YYYY-MM-DD"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="初始资金">
          <el-input-number v-model="backtestForm.initial_capital" :min="100000" :step="100000" style="width: 100%" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="runVisible = false">取消</el-button>
        <el-button type="primary" :loading="running" @click="runBacktest">
          {{ running ? '回测中...' : '开始回测' }}
        </el-button>
      </template>
    </el-dialog>
    
    <!-- Backtest Detail Dialog -->
    <el-dialog v-model="detailVisible" title="回测详情" width="1000px">
      <div v-if="selectedBacktest" class="backtest-detail">
        <el-descriptions :column="3" border>
          <el-descriptions-item label="回测名称">{{ selectedBacktest.name }}</el-descriptions-item>
          <el-descriptions-item label="回测区间">{{ selectedBacktest.start_date }} ~ {{ selectedBacktest.end_date }}</el-descriptions-item>
          <el-descriptions-item label="初始资金">¥{{ (selectedBacktest.initial_capital / 10000).toFixed(0) }}万</el-descriptions-item>
        </el-descriptions>
        
        <h3 style="margin: 20px 0 10px 0;">核心指标</h3>
        <el-row :gutter="20">
          <el-col :span="6">
            <div class="metric-card">
              <div class="metric-label">总收益</div>
              <div :class="['metric-value', selectedBacktest.total_return >= 0 ? 'profit' : 'loss']">
                {{ selectedBacktest.total_return >= 0 ? '+' : '' }}{{ selectedBacktest.total_return?.toFixed(2) }}%
              </div>
            </div>
          </el-col>
          <el-col :span="6">
            <div class="metric-card">
              <div class="metric-label">年化收益</div>
              <div :class="['metric-value', selectedBacktest.annual_return >= 0 ? 'profit' : 'loss']">
                {{ selectedBacktest.annual_return >= 0 ? '+' : '' }}{{ selectedBacktest.annual_return?.toFixed(2) }}%
              </div>
            </div>
          </el-col>
          <el-col :span="6">
            <div class="metric-card">
              <div class="metric-label">夏普比率</div>
              <div class="metric-value">{{ selectedBacktest.sharpe_ratio?.toFixed(2) || '0.00' }}</div>
            </div>
          </el-col>
          <el-col :span="6">
            <div class="metric-card">
              <div class="metric-label">最大回撤</div>
              <div class="metric-value loss">{{ selectedBacktest.max_drawdown?.toFixed(2) || '0.00' }}%</div>
            </div>
          </el-col>
        </el-row>
        
        <el-row :gutter="20" style="margin-top: 20px;">
          <el-col :span="8">
            <div class="metric-card">
              <div class="metric-label">胜率</div>
              <div class="metric-value">{{ selectedBacktest.win_rate?.toFixed(2) || '0.00' }}%</div>
            </div>
          </el-col>
          <el-col :span="8">
            <div class="metric-card">
              <div class="metric-label">盈亏比</div>
              <div class="metric-value">{{ selectedBacktest.profit_loss_ratio?.toFixed(2) || '0.00' }}</div>
            </div>
          </el-col>
          <el-col :span="8">
            <div class="metric-card">
              <div class="metric-label">总交易次数</div>
              <div class="metric-value">{{ selectedBacktest.total_trades || 0 }}</div>
            </div>
          </el-col>
        </el-row>
        
        <!-- Equity Curve Placeholder -->
        <h3 style="margin: 20px 0 10px 0;">收益曲线</h3>
        <div class="chart-placeholder">
          <div style="text-align: center; padding: 60px; color: #999;">
            <el-icon size="40"><DataAnalysis /></el-icon>
            <p style="margin-top: 10px;">收益曲线图（ECharts 图表，后续版本完善）</p>
          </div>
        </div>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import api from '@/api'
import { ElMessage, ElMessageBox } from 'element-plus'

const loading = ref(false)
const running = ref(false)
const backtests = ref([])
const strategies = ref([])
const runVisible = ref(false)
const detailVisible = ref(false)
const selectedBacktest = ref(null)

const backtestForm = reactive({
  name: '',
  strategy_id: null,
  start_date: '2023-01-01',
  end_date: '2023-12-31',
  initial_capital: 1000000
})

const loadBacktests = async () => {
  loading.value = true
  try {
    const response = await api.get('/backtest/results')
    backtests.value = response.data.backtests
  } catch (error) {
    ElMessage.error('加载回测记录失败')
  } finally {
    loading.value = false
  }
}

const loadStrategies = async () => {
  try {
    const response = await api.get('/strategies/list')
    strategies.value = response.data.strategies
  } catch (error) {
    // Ignore error
  }
}

const showRunDialog = () => {
  backtestForm.name = '回测_' + new Date().toISOString().slice(0, 10)
  backtestForm.strategy_id = null
  backtestForm.start_date = '2023-01-01'
  backtestForm.end_date = '2023-12-31'
  backtestForm.initial_capital = 1000000
  runVisible.value = true
}

const runBacktest = async () => {
  if (!backtestForm.name) {
    ElMessage.warning('请输入回测名称')
    return
  }
  
  running.value = true
  try {
    const response = await api.post('/backtest/run', backtestForm)
    ElMessage.success('回测完成')
    runVisible.value = false
    loadBacktests()
  } catch (error) {
    ElMessage.error('回测失败')
  } finally {
    running.value = false
  }
}

const viewDetail = async (backtest) => {
  try {
    const response = await api.get(`/backtest/results/${backtest.id}`)
    selectedBacktest.value = response.data
    detailVisible.value = true
  } catch (error) {
    ElMessage.error('加载详情失败')
  }
}

const deleteBacktest = async (backtest) => {
  try {
    await ElMessageBox.confirm(`确定要删除回测记录 "${backtest.name}" 吗？`, '确认删除', {
      type: 'warning'
    })
    
    await api.delete(`/backtest/results/${backtest.id}`)
    ElMessage.success('删除成功')
    loadBacktests()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

const getStatusType = (status) => {
  const map = {
    pending: 'info',
    running: 'warning',
    completed: 'success',
    failed: 'danger'
  }
  return map[status] || 'info'
}

const getStatusText = (status) => {
  const map = {
    pending: '等待中',
    running: '运行中',
    completed: '已完成',
    failed: '失败'
  }
  return map[status] || status
}

onMounted(() => {
  loadBacktests()
  loadStrategies()
})
</script>

<style scoped>
.backtest-layout {
  min-height: 100vh;
  background-color: #f5f7fa;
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

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.profit {
  color: #f56c6c;
  font-weight: bold;
}

.loss {
  color: #67c23a;
  font-weight: bold;
}

.backtest-detail {
  padding: 20px;
}

.metric-card {
  background: #f5f7fa;
  padding: 20px;
  border-radius: 8px;
  text-align: center;
  margin-bottom: 20px;
}

.metric-label {
  font-size: 14px;
  color: #666;
  margin-bottom: 10px;
}

.metric-value {
  font-size: 24px;
  font-weight: bold;
  color: #333;
}

.chart-placeholder {
  background: #f5f7fa;
  border-radius: 8px;
  margin-top: 20px;
}
</style>
