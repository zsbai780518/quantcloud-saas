<template>
  <div class="trading-layout">
    <div class="content-header">
      <h1>交易管理</h1>
    </div>
    
    <div class="content-body">
      <!-- Quick Trade Panel -->
      <el-row :gutter="20" class="mb-20">
        <el-col :span="12">
          <el-card>
            <template #header>
              <div class="card-header">
                <span>快速买入</span>
              </div>
            </template>
            <el-form :model="buyForm" label-width="80px">
              <el-form-item label="股票代码">
                <el-input v-model="buyForm.symbol" placeholder="如：600519.SH" />
              </el-form-item>
              <el-form-item label="买入价格">
                <el-input-number v-model="buyForm.price" :min="0.01" :step="0.01" style="width: 100%" />
              </el-form-item>
              <el-form-item label="买入数量">
                <el-input-number v-model="buyForm.quantity" :min="100" :step="100" style="width: 100%" />
              </el-form-item>
              <el-form-item>
                <el-button type="success" style="width: 100%" @click="placeOrder('buy')">
                  买入
                </el-button>
              </el-form-item>
            </el-form>
          </el-card>
        </el-col>
        
        <el-col :span="12">
          <el-card>
            <template #header>
              <div class="card-header">
                <span>快速卖出</span>
              </div>
            </template>
            <el-form :model="sellForm" label-width="80px">
              <el-form-item label="股票代码">
                <el-input v-model="sellForm.symbol" placeholder="如：600519.SH" />
              </el-form-item>
              <el-form-item label="卖出价格">
                <el-input-number v-model="sellForm.price" :min="0.01" :step="0.01" style="width: 100%" />
              </el-form-item>
              <el-form-item label="卖出数量">
                <el-input-number v-model="sellForm.quantity" :min="100" :step="100" style="width: 100%" />
              </el-form-item>
              <el-form-item>
                <el-button type="danger" style="width: 100%" @click="placeOrder('sell')">
                  卖出
                </el-button>
              </el-form-item>
            </el-form>
          </el-card>
        </el-col>
      </el-row>
      
      <!-- Current Positions -->
      <el-card class="mb-20">
        <template #header>
          <div class="card-header">
            <span>当前持仓</span>
            <el-button type="primary" size="small" @click="loadPositions">
              <el-icon><Refresh /></el-icon>
              刷新
            </el-button>
          </div>
        </template>
        <el-table :data="positions" stripe style="width: 100%" v-loading="loading">
          <el-table-column prop="symbol" label="股票代码" width="150" />
          <el-table-column prop="quantity" label="持仓数量" width="120" />
          <el-table-column prop="available_quantity" label="可用数量" width="120" />
          <el-table-column prop="avg_cost" label="成本价" width="100">
            <template #default="{ row }">
              {{ row.avg_cost?.toFixed(2) || '0.00' }}
            </template>
          </el-table-column>
          <el-table-column prop="current_price" label="当前价" width="100">
            <template #default="{ row }">
              {{ row.current_price?.toFixed(2) || '0.00' }}
            </template>
          </el-table-column>
          <el-table-column prop="market_value" label="市值" width="120">
            <template #default="{ row }">
              ¥{{ row.market_value?.toLocaleString('zh-CN', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) || '0.00' }}
            </template>
          </el-table-column>
          <el-table-column label="浮动盈亏" width="120">
            <template #default="{ row }">
              <span :class="row.unrealized_pnl >= 0 ? 'profit' : 'loss'">
                {{ row.unrealized_pnl >= 0 ? '+' : '' }}¥{{ row.unrealized_pnl?.toLocaleString('zh-CN', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) || '0.00' }}
              </span>
            </template>
          </el-table-column>
          <el-table-column label="盈亏比例" width="100">
            <template #default="{ row }">
              <span :class="row.unrealized_pnl_ratio >= 0 ? 'profit' : 'loss'">
                {{ row.unrealized_pnl_ratio >= 0 ? '+' : '' }}{{ row.unrealized_pnl_ratio?.toFixed(2) || '0.00' }}%
              </span>
            </template>
          </el-table-column>
          <el-table-column label="操作">
            <template #default="{ row }">
              <el-button type="danger" size="small" @click="quickSell(row.symbol)">
                卖出
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-card>
      
      <!-- Order History -->
      <el-card class="mb-20">
        <template #header>
          <div class="card-header">
            <span>委托记录</span>
            <el-button type="primary" size="small" @click="loadOrders">
              <el-icon><Refresh /></el-icon>
              刷新
            </el-button>
          </div>
        </template>
        <el-table :data="orders" stripe style="width: 100%" v-loading="loading">
          <el-table-column prop="symbol" label="股票代码" width="150" />
          <el-table-column label="方向" width="80">
            <template #default="{ row }">
              <el-tag :type="row.side === 'buy' ? 'success' : 'danger'" size="small">
                {{ row.side === 'buy' ? '买入' : '卖出' }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="price" label="委托价" width="100">
            <template #default="{ row }">
              {{ row.price?.toFixed(2) || '市价' }}
            </template>
          </el-table-column>
          <el-table-column prop="quantity" label="数量" width="100" />
          <el-table-column prop="filled_quantity" label="成交数量" width="100" />
          <el-table-column prop="avg_fill_price" label="成交均价" width="100">
            <template #default="{ row }">
              {{ row.avg_fill_price?.toFixed(2) || '-' }}
            </template>
          </el-table-column>
          <el-table-column label="状态" width="100">
            <template #default="{ row }">
              <el-tag :type="getStatusType(row.status)" size="small">
                {{ getStatusText(row.status) }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="created_at" label="委托时间" width="180" />
          <el-table-column label="操作" width="100">
            <template #default="{ row }">
              <el-button
                v-if="row.status === 'submitted' || row.status === 'pending'"
                type="warning"
                size="small"
                @click="cancelOrder(row.id)"
              >
                撤单
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-card>
      
      <!-- Trade History -->
      <el-card>
        <template #header>
          <div class="card-header">
            <span>成交记录</span>
            <el-button type="primary" size="small" @click="loadTrades">
              <el-icon><Refresh /></el-icon>
              刷新
            </el-button>
          </div>
        </template>
        <el-table :data="trades" stripe style="width: 100%" v-loading="loading">
          <el-table-column prop="symbol" label="股票代码" width="150" />
          <el-table-column label="方向" width="80">
            <template #default="{ row }">
              <el-tag :type="row.side === 'buy' ? 'success' : 'danger'" size="small">
                {{ row.side === 'buy' ? '买入' : '卖出' }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="price" label="成交价" width="100">
            <template #default="{ row }">
              {{ row.price?.toFixed(2) }}
            </template>
          </el-table-column>
          <el-table-column prop="quantity" label="数量" width="100" />
          <el-table-column prop="commission" label="手续费" width="100">
            <template #default="{ row }">
              ¥{{ row.commission?.toFixed(2) }}
            </template>
          </el-table-column>
          <el-table-column prop="stamp_tax" label="印花税" width="100">
            <template #default="{ row }">
              ¥{{ row.stamp_tax?.toFixed(2) }}
            </template>
          </el-table-column>
          <el-table-column prop="total_amount" label="成交金额" width="120">
            <template #default="{ row }">
              ¥{{ row.total_amount?.toLocaleString('zh-CN', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) }}
            </template>
          </el-table-column>
          <el-table-column prop="trade_time" label="成交时间" width="180" />
        </el-table>
      </el-card>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import api from '@/api'
import { ElMessage, ElMessageBox } from 'element-plus'

const route = useRoute()
const loading = ref(false)
const positions = ref([])
const orders = ref([])
const trades = ref([])

const buyForm = reactive({
  symbol: '',
  price: 0,
  quantity: 100
})

const sellForm = reactive({
  symbol: '',
  price: 0,
  quantity: 100
})

const loadPositions = async () => {
  try {
    const response = await api.get('/users/positions')
    positions.value = response.data.positions
  } catch (error) {
    // Ignore error
  }
}

const loadOrders = async () => {
  try {
    const response = await api.get('/trading/orders')
    orders.value = response.data.orders
  } catch (error) {
    // Ignore error
  }
}

const loadTrades = async () => {
  try {
    const response = await api.get('/trading/trades')
    trades.value = response.data.trades
  } catch (error) {
    // Ignore error
  }
}

const placeOrder = async (side) => {
  const form = side === 'buy' ? buyForm : sellForm
  
  if (!form.symbol) {
    ElMessage.warning('请输入股票代码')
    return
  }
  
  if (!form.quantity || form.quantity < 100) {
    ElMessage.warning('买入数量至少 100 股')
    return
  }
  
  try {
    await api.post('/trading/order', {
      symbol: form.symbol,
      side: side,
      type: 'limit',
      price: form.price || undefined,
      quantity: form.quantity
    })
    
    ElMessage.success(`${side === 'buy' ? '买入' : '卖出'}委托已提交`)
    form.symbol = ''
    form.price = 0
    form.quantity = 100
    
    loadOrders()
    loadPositions()
  } catch (error) {
    ElMessage.error(error.response?.data?.detail || '委托失败')
  }
}

const quickSell = (symbol) => {
  sellForm.symbol = symbol
  ElMessage.info('已填入卖出代码，请设置价格和数量')
}

const cancelOrder = async (orderId) => {
  try {
    await ElMessageBox.confirm('确定要撤单吗？', '确认撤单', {
      type: 'warning'
    })
    
    await api.post(`/trading/orders/${orderId}/cancel`)
    ElMessage.success('撤单成功')
    loadOrders()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('撤单失败')
    }
  }
}

const getStatusType = (status) => {
  const map = {
    pending: 'info',
    submitted: 'warning',
    partial_filled: 'warning',
    filled: 'success',
    cancelled: 'info',
    rejected: 'danger'
  }
  return map[status] || 'info'
}

const getStatusText = (status) => {
  const map = {
    pending: '等待中',
    submitted: '已报',
    partial_filled: '部分成交',
    filled: '已成',
    cancelled: '已撤',
    rejected: '废单'
  }
  return map[status] || status
}

// Watch for URL params (from market page quick buy)
watch(() => route.query, (query) => {
  if (query.symbol && query.action === 'buy') {
    buyForm.symbol = query.symbol
  }
}, { immediate: true })

onMounted(() => {
  loadPositions()
  loadOrders()
  loadTrades()
})
</script>

<style scoped>
.trading-layout {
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

.mb-20 {
  margin-bottom: 20px;
}

.profit {
  color: #f56c6c;
  font-weight: bold;
}

.loss {
  color: #67c23a;
  font-weight: bold;
}
</style>
