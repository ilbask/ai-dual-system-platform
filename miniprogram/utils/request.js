// utils/request.js
const app = getApp()

/**
 * 封装的网络请求方法
 */
function request(options) {
  return new Promise((resolve, reject) => {
    wx.request({
      url: `${app.globalData.apiBase}${options.url}`,
      method: options.method || 'GET',
      data: options.data || {},
      header: {
        'content-type': 'application/json',
        ...options.header
      },
      timeout: options.timeout || 60000, // 默认60秒超时
      success: (res) => {
        if (res.statusCode === 200) {
          resolve(res.data)
        } else {
          reject({
            statusCode: res.statusCode,
            message: res.data.error || '请求失败'
          })
        }
      },
      fail: (err) => {
        reject({
          statusCode: -1,
          message: '网络请求失败',
          error: err
        })
      }
    })
  })
}

/**
 * GET 请求
 */
function get(url, data = {}, options = {}) {
  return request({
    url,
    method: 'GET',
    data,
    ...options
  })
}

/**
 * POST 请求
 */
function post(url, data = {}, options = {}) {
  return request({
    url,
    method: 'POST',
    data,
    ...options
  })
}

module.exports = {
  request,
  get,
  post
}
