// pages/stock/stock.js
const app = getApp()

Page({
  data: {
    stockInput: '',
    loading: false,
    result: null,
    popularStocks: [
      {code: '600519', name: '贵州茅台'},
      {code: '000858', name: '五粮液'},
      {code: '601318', name: '中国平安'},
      {code: '600036', name: '招商银行'},
      {code: 'AAPL', name: '苹果'},
      {code: 'TSLA', name: '特斯拉'}
    ]
  },

  onLoad() {
    console.log('股票分析页面加载')
  },

  onStockInput(e) {
    this.setData({
      stockInput: e.detail.value
    })
  },

  onSelectStock(e) {
    const code = e.currentTarget.dataset.code
    const name = e.currentTarget.dataset.name
    
    this.setData({
      stockInput: `${name} (${code})`
    })
  },

  onAnalyze() {
    const stockInput = this.data.stockInput.trim()
    
    if (!stockInput) {
      wx.showToast({
        title: '请输入股票代码或名称',
        icon: 'none'
      })
      return
    }

    this.setData({ loading: true, result: null })

    // 使用统一的后端 API（端口 5001）
    const apiBase = app.globalData.apiBase

    wx.request({
      url: `${apiBase}/stock/analyze`,
      method: 'POST',
      data: {
        stock_code: stockInput
      },
      header: {
        'content-type': 'application/json'
      },
      timeout: 60000,  // 60秒超时
      success: (res) => {
        if (res.data.code === 200) {
          this.setData({
            result: res.data.data
          })
        } else {
          wx.showToast({
            title: res.data.message || '分析失败',
            icon: 'none',
            duration: 2000
          })
        }
      },
      fail: (err) => {
        console.error('请求失败:', err)
        wx.showToast({
          title: '网络请求失败',
          icon: 'none',
          duration: 2000
        })
      },
      complete: () => {
        this.setData({ loading: false })
      }
    })
  },

  onNewAnalysis() {
    this.setData({
      result: null,
      stockInput: ''
    })
  }
})
