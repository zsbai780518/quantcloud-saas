<template>
  <div class="market-layout">
    <div class="content-header">
      <h1>行情中心</h1>
      <el-input
        v-model="searchQuery"
        placeholder="搜索股票/代码"
        style="width: 300px"
        prefix-icon="Search"
        @input="handleSearch"
      />
    </div>
    
    <div class="content-body">
      <!-- Stock List -->
      <el-card>
        <template #header>
          <div class="card-header">
            <span>股票列表</span>
            <el-button type="primary" size="small" @click="loadStocks">
              <el-icon><Refresh /></el-icon>
              刷新
            </el-button>
          </div>
        </template>
        
        <el-table :data="stocks" stripe style="width: 100%" v-loading="loading">
          <el-table-column prop="symbol" label="代码" width="120" />
          <el-table-column prop="name" label="名称" width="120" />
          <el-table-column label="最新价" width="100">
            <template #default="{ row }">
              <span :class="getPriceClass(row)">{{ row.current_price?.toFixed(2) || '-' }}</span>
            </template>
          </el-table-column>
          <el-table-column label="涨跌幅" width="100">
            <template #default="{ row }">
              <span :class="getPriceClass(row)">
                {{ row.change_ratio >= 0 ? '+' : '' }}{{ row.change_ratio?.toFixed(2) || '0.00' }}%
              </span>
            </template>
          </el-table-column>
          <el-table-column label="涨跌额" width="100">
            <template #default="{ row }">
              <span :class="getPriceClass(row)">
                {{ row.change >= 0 ? '+' : '' }}{{ row.change?.toFixed(2) || '0.00' }}
              </span>
            </template>
          </el-table-column>
          <el-table-column prop="volume" label="成交量" width="120">
            <template #default="{ row }">
              {{ formatNumber(row.volume) }}
            </template>
          </el-table-column>
          <el-table-column prop="amount" label="成交额" width="120">
            <template #default="{ row }">
              {{ formatAmount(row.amount) }}
            </template>
          </el-table-column>
          <el-table-column label="操作" fixed="right">
            <template #default="{ row }">
              <el-button type="primary" size="small" @click="viewDetail(row)">
                详情
              </el-button>
              <el-button type="success" size="small" @click="quickBuy(row)">
                买入
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-card>
      
      <!-- Stock Detail Dialog -->
      <el-dialog v-model="detailVisible" title="股票详情" width="800px">
        <div v-if="selectedStock" class="stock-detail">
          <div class="stock-header">
            <h2>{{ selectedStock.name }} ({{ selectedStock.symbol }})</h2>
            <div :class="['price', getPriceClass(selectedStock)]">
              ¥{{ selectedStock.current_price?.toFixed(2) }}
              <span class="change">{{ selectedStock.change_ratio >= 0 ? '+' : '' }}{{ selectedStock.change_ratio?.toFixed(2) }}%</span>
            </div>
          </div>
          
          <el-descriptions :column="3" border>
            <el-descriptions-item label="今开">{{ selectedStock.open?.toFixed(2) }}</el-descriptions-item>
            <el-descriptions-item label="昨收">{{ selectedStock.prev_close?.toFixed(2) }}</el-descriptions-item>
            <el-descriptions-item label="最高">{{ selectedStock.high?.toFixed(2) }}</el-descriptions-item>
            <el-descriptions-item label="最低">{{ selectedStock.low?.toFixed(2) }}</el-descriptions-item>
            <el-descriptions-item label="成交量">{{ formatNumber(selectedStock.volume) }}</el-descriptions-item>
            <el-descriptions-item label="成交额">{{ formatAmount(selectedStock.amount) }}</el-descriptions-item>
            <el-descriptions-item label="买一价">{{ selectedStock.bid_price?.toFixed(2) }}</el-descriptions-item>
            <el-descriptions-item label="买一量">{{ selectedStock.bid_volume }}</el-descriptions-item>
            <el-descriptions-item label="卖一价">{{ selectedStock.ask_price?.toFixed(2) }}</el-descriptions-item>
            <el-descriptions-item label="卖一量">{{ selectedStock.ask_volume }}</el-descriptions-item>
          </el-descriptions>
          
          <!-- Mock Chart -->
          <div class="chart-placeholder">
            <div style="text-align: center; padding: 60px; color: #999;">
              <el-icon size="40"><TrendCharts /></el-icon>
              <p style="margin-top: 10px;">K 线图/分时图（后续版本实现）</p>
            </div>
          </div>
        </div>
      </el-dialog>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import api from '@/api'
import { ElMessage } from 'element-plus'

const router = useRouter()
const loading = ref(false)
const searchQuery = ref('')
const stocks = ref([])
const detailVisible = ref(false)
const selectedStock = ref(null)

const loadStocks = async () => {
  loading.value = true
  try {
    const response = await api.get('/market/stocks')
    const stockList = response.data.stocks
    
    // Fetch quotes for all stocks
    const symbols = stockList.map(s => s.symbol).join(',')
    const quotesResponse = await api.get(`/market/quotes?symbols=${symbols}`)
    
    // Merge stock info with quotes
    stocks.value = quotesResponse.data.quotes.map(quote => {
      const stockInfo = stockList.find(s => s.symbol === quote.symbol)
      return { ...stockInfo, ...quote }
    })
  } catch (error) {
    ElMessage.error('加载行情失败')
  } finally {
    loading.value = false
  }
}

const handleSearch = async () => {
  if (!searchQuery.value) {
    loadStocks()
    return
  }
  
  try {
    const response = await api.get(`/market/search?q=${searchQuery.value}`)
    const searchResults = response.data.results
    
    if (searchResults.length > 0) {
      const symbols = searchResults.map(s => s.symbol).join(',')
      const quotesResponse = await api.get(`/market/quotes?symbols=${symbols}`)
      
      stocks.value = quotesResponse.data.quotes.map(quote => {
        const stockInfo = searchResults.find(s => s.symbol === quote.symbol)
        return { ...stockInfo, ...quote }
      })
    }
  } catch (error) {
    ElMessage.error('搜索失败')
  }
}

const viewDetail = async (stock) => {
  selectedStock.value = stock
  detailVisible.value = true
  
  // Refresh quote
  try {
    const response = await api.get(`/market/quote/${stock.symbol}`)
    selectedStock.value = { ...stock, ...response.data }
  } catch (error) {
    // Use existing data
  }
}

const quickBuy = (stock) => {
  router.push(`/trading?symbol=${stock.symbol}&action=buy`)
}

const getPriceClass = (row) => {
  if (!row.change_ratio) return ''
  return row.change_ratio >= 0 ? 'price-up' : 'price-down'
}

const formatNumber = (num) => {
  if (!num) return '0'
  if (num >= 100000000) return (num / 100000000).toFixed(2) + '亿'
  if (num >= 10000) return (num / 10000).toFixed(2) + '万'
  return num.toString()
}

const formatAmount = (amount) => {
  if (!amount) return '0'
  if (amount >= 100000000) return '¥' + (amount / 100000000).toFixed(2) + '亿'
  if (amount >= 10000) return '¥' + (amount / 10000).toFixed(2) + '万'
  return '¥' + amount.toFixed(2)
}

onMounted(() => {
  loadStocks()
})
</script>

<style scoped>
.market-layout {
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

.price-up {
  color: #f56c6c;
  font-weight: bold;
}

.price-down {
  color: #67c23a;
  font-weight: bold;
}

.stock-detail {
  padding: 20px;
}

.stock-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 20px;
  border-bottom: 1px solid #e6e6e6;
}

.stock-header h2 {
  margin: 0;
  color: #333;
}

.stock-header .price {
  font-size: 28px;
  font-weight: bold;
}

.stock-header .change {
  font-size: 16px;
  margin-left: 10px;
}

.chart-placeholder {
  margin-top: 20px;
  background: #f5f7fa;
  border-radius: 8px;
}
</style>
