<template>
  <div class="strategies-layout">
    <div class="content-header">
      <h1>策略研发</h1>
      <el-button type="primary" @click="showCreateDialog">
        <el-icon><Plus /></el-icon>
        创建策略
      </el-button>
    </div>
    
    <div class="content-body">
      <!-- Strategy Templates -->
      <el-card class="mb-20">
        <template #header>
          <div class="card-header">
            <span>策略模板</span>
          </div>
        </template>
        <el-row :gutter="20">
          <el-col :span="8" v-for="template in templates" :key="template.name">
            <el-card class="template-card" shadow="hover" @click="useTemplate(template)">
              <div class="template-header">
                <el-tag :type="getDifficultyType(template.difficulty)" size="small">
                  {{ getDifficultyText(template.difficulty) }}
                </el-tag>
                <el-tag type="info" size="small">{{ template.category }}</el-tag>
              </div>
              <h3 class="template-title">{{ template.name }}</h3>
              <p class="template-desc">{{ template.description }}</p>
              <div class="template-footer">
                <el-button type="primary" size="small" @click.stop="useTemplate(template)">
                  使用此模板
                </el-button>
              </div>
            </el-card>
          </el-col>
        </el-row>
      </el-card>
      
      <!-- My Strategies -->
      <el-card>
        <template #header>
          <div class="card-header">
            <span>我的策略</span>
            <el-button type="primary" size="small" @click="loadStrategies">
              <el-icon><Refresh /></el-icon>
              刷新
            </el-button>
          </div>
        </template>
        
        <el-table :data="strategies" stripe style="width: 100%" v-loading="loading">
          <el-table-column prop="name" label="策略名称" width="200" />
          <el-table-column prop="description" label="描述" />
          <el-table-column label="类型" width="100">
            <template #default="{ row }">
              <el-tag :type="row.strategy_type === 'template' ? 'success' : 'info'" size="small">
                {{ row.strategy_type === 'template' ? '模板' : '自定义' }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="状态" width="100">
            <template #default="{ row }">
              <el-tag :type="row.is_active ? 'success' : 'info'" size="small">
                {{ row.is_active ? '运行中' : '已停止' }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="总收益" width="100">
            <template #default="{ row }">
              <span :class="row.total_return >= 0 ? 'profit' : 'loss'">
                {{ row.total_return >= 0 ? '+' : '' }}{{ row.total_return?.toFixed(2) || '0.00' }}%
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
          <el-table-column label="创建时间" width="180">
            <template #default="{ row }">
              {{ formatDate(row.created_at) }}
            </template>
          </el-table-column>
          <el-table-column label="操作" width="200" fixed="right">
            <template #default="{ row }">
              <el-button type="primary" size="small" @click="editStrategy(row)">
                编辑
              </el-button>
              <el-button :type="row.is_active ? 'warning' : 'success'" size="small" @click="toggleStrategy(row)">
                {{ row.is_active ? '停止' : '运行' }}
              </el-button>
              <el-button type="danger" size="small" @click="deleteStrategy(row)">
                删除
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-card>
    </div>
    
    <!-- Create Strategy Dialog -->
    <el-dialog v-model="createVisible" title="创建策略" width="900px">
      <el-form :model="strategyForm" label-width="100px">
        <el-form-item label="策略名称">
          <el-input v-model="strategyForm.name" placeholder="输入策略名称" />
        </el-form-item>
        <el-form-item label="策略描述">
          <el-input v-model="strategyForm.description" type="textarea" placeholder="策略描述" />
        </el-form-item>
        <el-form-item label="策略类型">
          <el-radio-group v-model="strategyForm.strategy_type">
            <el-radio label="custom">自定义</el-radio>
            <el-radio label="template">模板</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="策略代码" v-if="strategyForm.strategy_type === 'custom'">
          <el-input
            v-model="strategyForm.code"
            type="textarea"
            :rows="15"
            placeholder="输入 Python 策略代码"
            style="font-family: monospace"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="createVisible = false">取消</el-button>
        <el-button type="primary" @click="createStrategy">创建</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import api from '@/api'
import { ElMessage, ElMessageBox } from 'element-plus'

const loading = ref(false)
const templates = ref([])
const strategies = ref([])
const createVisible = ref(false)

const strategyForm = reactive({
  name: '',
  description: '',
  strategy_type: 'custom',
  code: '',
  template_id: null
})

const loadTemplates = async () => {
  try {
    const response = await api.get('/strategies/templates')
    templates.value = response.data.templates
  } catch (error) {
    ElMessage.error('加载模板失败')
  }
}

const loadStrategies = async () => {
  loading.value = true
  try {
    const response = await api.get('/strategies/list')
    strategies.value = response.data.strategies
  } catch (error) {
    ElMessage.error('加载策略失败')
  } finally {
    loading.value = false
  }
}

const showCreateDialog = () => {
  strategyForm.name = ''
  strategyForm.description = ''
  strategyForm.strategy_type = 'custom'
  strategyForm.code = ''
  strategyForm.template_id = null
  createVisible.value = true
}

const useTemplate = (template) => {
  strategyForm.name = template.name + '_copy'
  strategyForm.description = template.description
  strategyForm.strategy_type = 'template'
  strategyForm.code = template.code
  strategyForm.template_id = template.name
  createVisible.value = true
}

const createStrategy = async () => {
  if (!strategyForm.name) {
    ElMessage.warning('请输入策略名称')
    return
  }
  
  try {
    await api.post('/strategies/create', strategyForm)
    ElMessage.success('策略创建成功')
    createVisible.value = false
    loadStrategies()
  } catch (error) {
    ElMessage.error('创建失败')
  }
}

const editStrategy = (strategy) => {
  ElMessage.info('编辑功能开发中')
}

const toggleStrategy = async (strategy) => {
  ElMessage.info('策略启停功能开发中')
}

const deleteStrategy = async (strategy) => {
  try {
    await ElMessageBox.confirm(`确定要删除策略 "${strategy.name}" 吗？`, '确认删除', {
      type: 'warning'
    })
    
    await api.delete(`/strategies/${strategy.id}`)
    ElMessage.success('删除成功')
    loadStrategies()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

const getDifficultyType = (difficulty) => {
  const map = {
    beginner: '',
    intermediate: 'warning',
    advanced: 'danger'
  }
  return map[difficulty] || ''
}

const getDifficultyText = (difficulty) => {
  const map = {
    beginner: '入门',
    intermediate: '进阶',
    advanced: '高级'
  }
  return map[difficulty] || difficulty
}

const formatDate = (dateStr) => {
  if (!dateStr) return '-'
  return new Date(dateStr).toLocaleDateString('zh-CN')
}

onMounted(() => {
  loadTemplates()
  loadStrategies()
})
</script>

<style scoped>
.strategies-layout {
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

.template-card {
  margin-bottom: 20px;
  cursor: pointer;
  transition: transform 0.2s;
}

.template-card:hover {
  transform: translateY(-4px);
}

.template-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 10px;
}

.template-title {
  font-size: 16px;
  color: #333;
  margin: 0 0 8px 0;
}

.template-desc {
  font-size: 13px;
  color: #666;
  margin: 0 0 15px 0;
  line-height: 1.5;
}

.template-footer {
  text-align: right;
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
