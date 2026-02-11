<template>
  <div class="min-h-screen bg-dashboard-bg p-4">
    <!-- 顶部标题栏 -->
    <header class="flex items-center justify-between mb-6 px-4 py-3 bg-dashboard-card rounded-lg border border-dashboard-border">
      <div class="flex items-center gap-3">
        <div class="w-10 h-10 bg-gradient-to-br from-neon-blue to-blue-600 rounded-lg flex items-center justify-center">
          <svg class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"></path>
          </svg>
        </div>
        <div>
          <h1 class="text-2xl font-bold text-white tracking-wide">智能充电运营管理平台</h1>
          <p class="text-sm text-gray-400">Intelligent Charging Operation Management Platform</p>
        </div>
      </div>
      <div class="text-right">
        <p class="text-lg font-mono text-neon-blue">{{ currentDate }}</p>
        <p class="text-2xl font-mono text-white">{{ currentTime }}</p>
      </div>
    </header>

    <!-- 统计卡片行 -->
    <div class="grid grid-cols-4 gap-4 mb-6">
      <StatCard 
        v-for="stat in todayStats" 
        :key="stat.title"
        :title="stat.title"
        :value="stat.value"
        :unit="stat.unit"
        :color="stat.color"
      />
    </div>

    <!-- 中间图表区域 -->
    <div class="grid grid-cols-3 gap-4 mb-6">
      <!-- 当日充电趋势 -->
      <div class="col-span-1 bg-dashboard-card rounded-lg border border-dashboard-border p-4">
        <h3 class="text-lg font-semibold text-white mb-4 flex items-center gap-2">
          <span class="w-1 h-5 bg-neon-blue rounded"></span>
          当日充电趋势
        </h3>
        <div ref="todayChart" class="h-64"></div>
      </div>

      <!-- 站点地图 -->
      <div class="col-span-1 bg-dashboard-card rounded-lg border border-dashboard-border p-4">
        <h3 class="text-lg font-semibold text-white mb-4 flex items-center gap-2">
          <span class="w-1 h-5 bg-neon-green rounded"></span>
          站点分布
        </h3>
        <div ref="mapChart" class="h-64"></div>
      </div>

      <!-- 设备状态 -->
      <div class="col-span-1 bg-dashboard-card rounded-lg border border-dashboard-border p-4">
        <h3 class="text-lg font-semibold text-white mb-4 flex items-center gap-2">
          <span class="w-1 h-5 bg-neon-yellow rounded"></span>
          设备状态
        </h3>
        <div ref="statusChart" class="h-64"></div>
      </div>
    </div>

    <!-- 底部图表区域 -->
    <div class="grid grid-cols-2 gap-4">
      <!-- 月度趋势 -->
      <div class="bg-dashboard-card rounded-lg border border-dashboard-border p-4">
        <h3 class="text-lg font-semibold text-white mb-4 flex items-center gap-2">
          <span class="w-1 h-5 bg-neon-orange rounded"></span>
          月度充电趋势
        </h3>
        <div ref="monthChart" class="h-56"></div>
      </div>

      <!-- 站点排名 -->
      <div class="bg-dashboard-card rounded-lg border border-dashboard-border p-4">
        <h3 class="text-lg font-semibold text-white mb-4 flex items-center gap-2">
          <span class="w-1 h-5 bg-neon-red rounded"></span>
          站点充电量排名
        </h3>
        <div ref="rankChart" class="h-56"></div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import * as echarts from 'echarts'
import StatCard from './components/StatCard.vue'

// 当前时间
const currentDate = ref('')
const currentTime = ref('')
let timeTimer = null

const updateTime = () => {
  const now = new Date()
  const weekdays = ['星期日', '星期一', '星期二', '星期三', '星期四', '星期五', '星期六']
  currentDate.value = `${now.getFullYear()}年${String(now.getMonth() + 1).padStart(2, '0')}月${String(now.getDate()).padStart(2, '0')}日 ${weekdays[now.getDay()]}`
  currentTime.value = `${String(now.getHours()).padStart(2, '0')}:${String(now.getMinutes()).padStart(2, '0')}:${String(now.getSeconds()).padStart(2, '0')}`
}

// 统计数据
const todayStats = ref([
  { title: '当日充电次数', value: '1,029', unit: '次', color: 'blue' },
  { title: '当日充电量', value: '19,260.58', unit: 'kWh', color: 'green' },
  { title: '当日充电金额', value: '14,199.90', unit: '元', color: 'yellow' },
  { title: '当日服务费', value: '6,267.84', unit: '元', color: 'orange' },
])

// 图表引用
const todayChart = ref(null)
const mapChart = ref(null)
const statusChart = ref(null)
const monthChart = ref(null)
const rankChart = ref(null)

let charts = []

onMounted(() => {
  updateTime()
  timeTimer = setInterval(updateTime, 1000)
  
  initTodayChart()
  initMapChart()
  initStatusChart()
  initMonthChart()
  initRankChart()
})

onUnmounted(() => {
  if (timeTimer) clearInterval(timeTimer)
  charts.forEach(chart => chart.dispose())
})

// 当日趋势图
const initTodayChart = () => {
  const chart = echarts.init(todayChart.value)
  charts.push(chart)
  
  const hours = Array.from({length: 24}, (_, i) => `${String(i).padStart(2, '0')}:00`)
  const data = hours.map(() => Math.floor(Math.random() * 2000) + 500)
  
  chart.setOption({
    backgroundColor: 'transparent',
    grid: { left: '10%', right: '5%', top: '10%', bottom: '15%' },
    xAxis: {
      type: 'category',
      data: hours,
      axisLine: { lineStyle: { color: '#1e4976' } },
      axisLabel: { color: '#8b9dc3', fontSize: 10 }
    },
    yAxis: {
      type: 'value',
      axisLine: { lineStyle: { color: '#1e4976' } },
      axisLabel: { color: '#8b9dc3', fontSize: 10 },
      splitLine: { lineStyle: { color: '#1e4976', type: 'dashed' } }
    },
    series: [{
      data,
      type: 'line',
      smooth: true,
      symbol: 'none',
      lineStyle: { color: '#00d4ff', width: 2 },
      areaStyle: {
        color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: 'rgba(0, 212, 255, 0.3)' },
          { offset: 1, color: 'rgba(0, 212, 255, 0.05)' }
        ])
      }
    }]
  })
}

// 地图（使用散点图模拟）
const initMapChart = () => {
  const chart = echarts.init(mapChart.value)
  charts.push(chart)
  
  const data = [
    {name: '站点A', value: [116.4, 39.9, 100]},
    {name: '站点B', value: [121.4, 31.2, 80]},
    {name: '站点C', value: [113.2, 23.1, 120]},
    {name: '站点D', value: [114.0, 22.5, 90]},
    {name: '站点E', value: [117.2, 31.8, 110]},
  ]
  
  chart.setOption({
    backgroundColor: 'transparent',
    geo: {
      map: 'china',
      roam: false,
      itemStyle: {
        areaColor: '#132f4c',
        borderColor: '#1e4976'
      },
      emphasis: {
        itemStyle: { areaColor: '#1e4976' }
      }
    },
    series: [{
      type: 'scatter',
      coordinateSystem: 'geo',
      data,
      symbolSize: val => val[2] / 5,
      itemStyle: {
        color: '#00ff88',
        shadowBlur: 10,
        shadowColor: '#00ff88'
      }
    }]
  })
}

// 设备状态饼图
const initStatusChart = () => {
  const chart = echarts.init(statusChart.value)
  charts.push(chart)
  
  chart.setOption({
    backgroundColor: 'transparent',
    series: [{
      type: 'pie',
      radius: ['40%', '70%'],
      center: ['50%', '50%'],
      data: [
        { value: 1048, name: '空闲', itemStyle: { color: '#00d4ff' } },
        { value: 735, name: '充电中', itemStyle: { color: '#00ff88' } },
        { value: 580, name: '已预约', itemStyle: { color: '#ffeb3b' } },
        { value: 484, name: '故障', itemStyle: { color: '#ff5252' } },
      ],
      label: {
        color: '#fff',
        fontSize: 11
      }
    }]
  })
}

// 月度趋势
const initMonthChart = () => {
  const chart = echarts.init(monthChart.value)
  charts.push(chart)
  
  const months = Array.from({length: 12}, (_, i) => `${i + 1}月`)
  const chargeData = months.map(() => Math.floor(Math.random() * 50000) + 30000)
  const amountData = months.map(() => Math.floor(Math.random() * 30000) + 20000)
  
  chart.setOption({
    backgroundColor: 'transparent',
    legend: {
      data: ['充电量(kWh)', '金额(元)'],
      textStyle: { color: '#8b9dc3', fontSize: 11 },
      top: 5
    },
    grid: { left: '10%', right: '5%', top: '20%', bottom: '15%' },
    xAxis: {
      type: 'category',
      data: months,
      axisLine: { lineStyle: { color: '#1e4976' } },
      axisLabel: { color: '#8b9dc3', fontSize: 10 }
    },
    yAxis: {
      type: 'value',
      axisLine: { lineStyle: { color: '#1e4976' } },
      axisLabel: { color: '#8b9dc3', fontSize: 10 },
      splitLine: { lineStyle: { color: '#1e4976', type: 'dashed' } }
    },
    series: [
      {
        name: '充电量(kWh)',
        type: 'bar',
        data: chargeData,
        itemStyle: { color: '#00d4ff' }
      },
      {
        name: '金额(元)',
        type: 'line',
        data: amountData,
        lineStyle: { color: '#ffeb3b', width: 2 },
        symbol: 'circle',
        symbolSize: 6
      }
    ]
  })
}

// 站点排名
const initRankChart = () => {
  const chart = echarts.init(rankChart.value)
  charts.push(chart)
  
  const stations = ['广福路站', '七彩云南站', '奥宸站', '871站', '豪生站', '北二环站']
  const data = [6750, 4320, 3890, 3450, 2980, 2560].reverse()
  
  chart.setOption({
    backgroundColor: 'transparent',
    grid: { left: '25%', right: '15%', top: '5%', bottom: '5%' },
    xAxis: {
      type: 'value',
      axisLine: { lineStyle: { color: '#1e4976' } },
      axisLabel: { color: '#8b9dc3', fontSize: 10 },
      splitLine: { lineStyle: { color: '#1e4976', type: 'dashed' } }
    },
    yAxis: {
      type: 'category',
      data: stations.reverse(),
      axisLine: { lineStyle: { color: '#1e4976' } },
      axisLabel: { color: '#fff', fontSize: 11 }
    },
    series: [{
      type: 'bar',
      data,
      itemStyle: {
        color: new echarts.graphic.LinearGradient(0, 0, 1, 0, [
          { offset: 0, color: '#00d4ff' },
          { offset: 1, color: '#0066ff' }
        ]),
        borderRadius: [0, 4, 4, 0]
      },
      label: {
        show: true,
        position: 'right',
        color: '#00d4ff',
        fontSize: 11,
        formatter: '{c} kWh'
      }
    }]
  })
}
</script>