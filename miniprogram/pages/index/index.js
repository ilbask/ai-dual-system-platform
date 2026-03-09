// pages/index/index.js
const app = getApp()

Page({
  data: {
    query: '',
    loading: false,
    examples: [
      "想去海边度假，放松心情，预算5000元左右",
      "适合带父母去的古城，希望节奏慢一点",
      "寻找小众文艺的地方，适合拍照和发小红书",
      "暑假带孩子去哪玩比较好",
      "预算3000元，3天2夜周边游推荐"
    ],
    aiInfo: null,
    cacheStats: null
  },

  onLoad() {
    // 页面加载时获取 AI 信息
    this.getAIInfo()
    // 获取缓存统计
    this.getCacheStats()
  },

  onShow() {
    // 页面显示时刷新缓存统计
    this.getCacheStats()
  },

  // 输入框内容变化
  onQueryInput(e) {
    this.setData({
      query: e.detail.value
    })
  },

  // 点击示例
  onExampleTap(e) {
    const query = e.currentTarget.dataset.query
    this.setData({
      query: query
    })
  },

  // 搜索
  onSearch() {
    const query = this.data.query.trim()
    
    if (!query) {
      wx.showToast({
        title: '请输入旅行需求',
        icon: 'none'
      })
      return
    }

    this.setData({ loading: true })

    wx.request({
      url: `${app.globalData.apiBase}/advice`,
      method: 'POST',
      data: {
        query: query
      },
      header: {
        'content-type': 'application/json'
      },
      success: (res) => {
        if (res.statusCode === 200) {
          // 保存到历史记录
          app.saveSearchHistory(query, res.data)
          
          // 跳转到结果页面
          wx.navigateTo({
            url: `/pages/result/result?data=${encodeURIComponent(JSON.stringify({
              query: query,
              result: res.data
            }))}`
          })
        } else {
          wx.showToast({
            title: res.data.error || '获取推荐失败',
            icon: 'none',
            duration: 2000
          })
        }
      },
      fail: (err) => {
        console.error('请求失败:', err)
        wx.showToast({
          title: '网络请求失败，请检查网络连接',
          icon: 'none',
          duration: 2000
        })
      },
      complete: () => {
        this.setData({ loading: false })
      }
    })
  },

  // 获取 AI 信息
  getAIInfo() {
    wx.request({
      url: `${app.globalData.apiBase}/ai-info`,
      method: 'GET',
      success: (res) => {
        if (res.statusCode === 200) {
          this.setData({
            aiInfo: res.data
          })
        }
      },
      fail: (err) => {
        console.error('获取 AI 信息失败:', err)
      }
    })
  },

  // 获取缓存统计
  getCacheStats() {
    wx.request({
      url: `${app.globalData.apiBase}/cache/stats`,
      method: 'GET',
      success: (res) => {
        if (res.statusCode === 200) {
          this.setData({
            cacheStats: res.data
          })
        }
      },
      fail: (err) => {
        console.log('获取缓存统计失败（可能未启用缓存）:', err)
      }
    })
  }
})
