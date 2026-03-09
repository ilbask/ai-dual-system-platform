// pages/history/history.js
const app = getApp()

Page({
  data: {
    history: []
  },

  onShow() {
    // 每次显示页面时刷新历史记录
    this.loadHistory()
  },

  // 加载历史记录
  loadHistory() {
    const history = app.globalData.searchHistory.map(item => {
      return {
        ...item,
        timeStr: this.formatTime(item.timestamp)
      }
    })
    
    this.setData({
      history: history
    })
  },

  // 格式化时间
  formatTime(timestamp) {
    const now = Date.now()
    const diff = now - timestamp
    
    // 小于1分钟
    if (diff < 60000) {
      return '刚刚'
    }
    
    // 小于1小时
    if (diff < 3600000) {
      return `${Math.floor(diff / 60000)}分钟前`
    }
    
    // 小于1天
    if (diff < 86400000) {
      return `${Math.floor(diff / 3600000)}小时前`
    }
    
    // 小于7天
    if (diff < 604800000) {
      return `${Math.floor(diff / 86400000)}天前`
    }
    
    // 显示具体日期
    const date = new Date(timestamp)
    return `${date.getMonth() + 1}月${date.getDate()}日`
  },

  // 点击历史记录
  onHistoryTap(e) {
    const index = e.currentTarget.dataset.index
    const item = this.data.history[index]
    
    // 跳转到结果页面
    wx.navigateTo({
      url: `/pages/result/result?data=${encodeURIComponent(JSON.stringify({
        query: item.query,
        result: item.result
      }))}`
    })
  },

  // 清空历史
  onClearHistory() {
    wx.showModal({
      title: '确认清空',
      content: '确定要清空所有搜索历史吗？',
      confirmColor: '#ff4d4f',
      success: (res) => {
        if (res.confirm) {
          app.clearSearchHistory()
          this.setData({
            history: []
          })
          wx.showToast({
            title: '已清空',
            icon: 'success'
          })
        }
      }
    })
  },

  // 前往首页
  onGoHome() {
    wx.switchTab({
      url: '/pages/index/index'
    })
  }
})
