import React, { useState } from 'react'
import axios from 'axios'

const API_URL = 'http://localhost:8000/predict'

function App() {
  const [formData, setFormData] = useState({
    gender: 'Female',
    age: '',
    hypertension: 0,
    heart_disease: 0,
    smoking_history: 'never',
    bmi: '',
    HbA1c_level: '',
    blood_glucose_level: ''
  })
  
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [activeTab, setActiveTab] = useState('form')

  const handleChange = (e) => {
    const { name, value, type } = e.target
    
    if (type === 'radio') {
      if (name === 'gender') {
        setFormData(prev => ({ ...prev, [name]: value }))
      } else {
        setFormData(prev => ({ ...prev, [name]: parseInt(value) }))
      }
      return
    }
    
    // Untuk semua input, update langsung
    setFormData(prev => ({
      ...prev,
      [name]: value
    }))
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError(null)
    setResult(null)

    const age = parseFloat(formData.age)
    const bmi = parseFloat(formData.bmi)
    const hba1c = parseFloat(formData.HbA1c_level)
    const bloodGlucose = parseFloat(formData.blood_glucose_level)

    if (isNaN(age) || age <= 0) {
      setError('Usia harus diisi dengan angka yang valid (1-150)')
      setLoading(false)
      return
    }
    if (isNaN(bmi) || bmi <= 0) {
      setError('BMI harus diisi dengan angka yang valid')
      setLoading(false)
      return
    }
    if (isNaN(hba1c) || hba1c <= 0) {
      setError('Kadar HbA1c harus diisi dengan angka yang valid')
      setLoading(false)
      return
    }
    if (isNaN(bloodGlucose) || bloodGlucose <= 0) {
      setError('Gula darah harus diisi dengan angka yang valid')
      setLoading(false)
      return
    }

    const parsedData = {
      gender: formData.gender,
      age: age,
      hypertension: formData.hypertension,
      heart_disease: formData.heart_disease,
      smoking_history: formData.smoking_history,
      bmi: bmi,
      HbA1c_level: hba1c,
      blood_glucose_level: bloodGlucose
    }

    try {
      const response = await axios.post(API_URL, parsedData)
      setResult(response.data)
      setActiveTab('result')
    } catch (err) {
      setError(err.response?.data?.detail || 'Terjadi kesalahan. Pastikan backend berjalan.')
    } finally {
      setLoading(false)
    }
  }

  const resetForm = () => {
    setFormData({
      gender: 'Female',
      age: '',
      hypertension: 0,
      heart_disease: 0,
      smoking_history: 'never',
      bmi: '',
      HbA1c_level: '',
      blood_glucose_level: ''
    })
    setResult(null)
    setError(null)
    setActiveTab('form')
  }

  return (
    <div className="min-h-screen bg-[#f4f4f0]">
      {/* Header */}
      <header className="sticky top-0 z-50 bg-white border-b-4 border-black">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-xl md:text-2xl font-black uppercase tracking-tighter">
                Diabetes<span className="text-[#a3e635]">Predictor</span>
              </h1>
              <p className="text-xs font-bold text-gray-500 mt-1">SVM Classification Model</p>
            </div>
            <div className="w-10 h-10 md:w-12 md:h-12 bg-[#c084fc] border-2 border-black rotate-12" style={{ boxShadow: '4px 4px 0px 0px black' }}></div>
          </div>
        </div>
      </header>

      {/* Hero Section */}
      <div className="relative bg-[#a3e635] border-b-4 border-black">
        <div className="max-w-7xl mx-auto px-4 py-8 md:py-12">
          <div className="max-w-2xl mx-auto text-center">
            <div className="inline-block bg-white border-2 border-black px-3 py-1 text-xs font-bold mb-3 rotate-[-1deg]" style={{ boxShadow: '3px 3px 0px 0px black' }}>
              AI HEALTH ASSISTANT
            </div>
            <h2 className="text-3xl md:text-5xl font-black leading-tight">
              Cek Risiko <br />
              <span className="bg-black text-white px-2 inline-block -rotate-1">Diabetes</span>
            </h2>
            <p className="text-sm md:text-base font-medium mt-3 opacity-80 max-w-md mx-auto">
              Isi data kesehatan Anda untuk prediksi menggunakan model SVM
            </p>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 py-8 md:py-12">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Left Column - Form */}
          <div>
            <div className="sticky top-24">
              <h3 className="text-xl font-black mb-4 flex items-center gap-2">
                <span>📝</span> Form Data Kesehatan
              </h3>
              
              <form onSubmit={handleSubmit} className="space-y-4">
                {/* Gender */}
                <div className="bg-white border-2 border-black p-4" style={{ boxShadow: '4px 4px 0px 0px black' }}>
                  <label className="block font-bold text-sm mb-2">👤 Gender</label>
                  <div className="flex gap-6">
                    <label className="flex items-center gap-2 cursor-pointer">
                      <input type="radio" name="gender" value="Female" checked={formData.gender === 'Female'} onChange={handleChange} className="w-4 h-4 cursor-pointer" />
                      <span className="font-medium">Female</span>
                    </label>
                    <label className="flex items-center gap-2 cursor-pointer">
                      <input type="radio" name="gender" value="Male" checked={formData.gender === 'Male'} onChange={handleChange} className="w-4 h-4 cursor-pointer" />
                      <span className="font-medium">Male</span>
                    </label>
                  </div>
                </div>

                {/* Age & BMI */}
                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                  <div className="bg-white border-2 border-black p-4" style={{ boxShadow: '4px 4px 0px 0px black' }}>
                    <label className="block font-bold text-sm mb-2">🎂 Usia (tahun)</label>
                    <input 
                      type="number" 
                      name="age" 
                      value={formData.age} 
                      onChange={handleChange} 
                      required 
                      className="w-full border-2 border-black p-3 bg-gray-50 focus:bg-white focus:outline-none focus:ring-2 focus:ring-[#a3e635] text-lg [appearance:textfield] [&::-webkit-outer-spin-button]:appearance-none [&::-webkit-inner-spin-button]:appearance-none" 
                      placeholder="45" 
                    />
                  </div>
                  <div className="bg-white border-2 border-black p-4" style={{ boxShadow: '4px 4px 0px 0px black' }}>
                    <label className="block font-bold text-sm mb-2">⚖️ BMI</label>
                    <input 
                      type="number" 
                      step="0.1" 
                      name="bmi" 
                      value={formData.bmi} 
                      onChange={handleChange} 
                      required 
                      className="w-full border-2 border-black p-3 bg-gray-50 focus:bg-white focus:outline-none focus:ring-2 focus:ring-[#a3e635] text-lg [appearance:textfield] [&::-webkit-outer-spin-button]:appearance-none [&::-webkit-inner-spin-button]:appearance-none" 
                      placeholder="25.5" 
                    />
                  </div>
                </div>

                {/* Hypertension & Heart Disease */}
                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                  <div className="bg-white border-2 border-black p-4" style={{ boxShadow: '4px 4px 0px 0px black' }}>
                    <label className="block font-bold text-sm mb-2">❤️ Hipertensi</label>
                    <div className="flex gap-6">
                      <label className="flex items-center gap-2 cursor-pointer">
                        <input type="radio" name="hypertension" value="0" checked={formData.hypertension === 0} onChange={handleChange} className="w-4 h-4" />
                        <span>Tidak</span>
                      </label>
                      <label className="flex items-center gap-2 cursor-pointer">
                        <input type="radio" name="hypertension" value="1" checked={formData.hypertension === 1} onChange={handleChange} className="w-4 h-4" />
                        <span>Ya</span>
                      </label>
                    </div>
                  </div>
                  <div className="bg-white border-2 border-black p-4" style={{ boxShadow: '4px 4px 0px 0px black' }}>
                    <label className="block font-bold text-sm mb-2">🫀 Penyakit Jantung</label>
                    <div className="flex gap-6">
                      <label className="flex items-center gap-2 cursor-pointer">
                        <input type="radio" name="heart_disease" value="0" checked={formData.heart_disease === 0} onChange={handleChange} className="w-4 h-4" />
                        <span>Tidak</span>
                      </label>
                      <label className="flex items-center gap-2 cursor-pointer">
                        <input type="radio" name="heart_disease" value="1" checked={formData.heart_disease === 1} onChange={handleChange} className="w-4 h-4" />
                        <span>Ya</span>
                      </label>
                    </div>
                  </div>
                </div>

                {/* Smoking History */}
                <div className="bg-white border-2 border-black p-4" style={{ boxShadow: '4px 4px 0px 0px black' }}>
                  <label className="block font-bold text-sm mb-2">🚬 Riwayat Merokok</label>
                  <select name="smoking_history" value={formData.smoking_history} onChange={handleChange} className="w-full border-2 border-black p-3 bg-gray-50 focus:bg-white focus:outline-none focus:ring-2 focus:ring-[#a3e635]">
                    <option value="never">Tidak Pernah</option>
                    <option value="former">Mantan Perokok</option>
                    <option value="current">Perokok Aktif</option>
                    <option value="not known">Tidak Diketahui</option>
                  </select>
                </div>

                {/* HbA1c & Blood Glucose */}
                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                  <div className="bg-white border-2 border-black p-4" style={{ boxShadow: '4px 4px 0px 0px black' }}>
                    <label className="block font-bold text-sm mb-2">🩸 Kadar HbA1c (%)</label>
                    <input 
                      type="number" 
                      step="0.1" 
                      name="HbA1c_level" 
                      value={formData.HbA1c_level} 
                      onChange={handleChange} 
                      required 
                      className="w-full border-2 border-black p-3 bg-gray-50 focus:bg-white focus:outline-none focus:ring-2 focus:ring-[#a3e635] text-lg [appearance:textfield] [&::-webkit-outer-spin-button]:appearance-none [&::-webkit-inner-spin-button]:appearance-none" 
                      placeholder="5.7" 
                    />
                  </div>
                  <div className="bg-white border-2 border-black p-4" style={{ boxShadow: '4px 4px 0px 0px black' }}>
                    <label className="block font-bold text-sm mb-2">💉 Gula Darah (mg/dL)</label>
                    <input 
                      type="number" 
                      name="blood_glucose_level" 
                      value={formData.blood_glucose_level} 
                      onChange={handleChange} 
                      required 
                      className="w-full border-2 border-black p-3 bg-gray-50 focus:bg-white focus:outline-none focus:ring-2 focus:ring-[#a3e635] text-lg [appearance:textfield] [&::-webkit-outer-spin-button]:appearance-none [&::-webkit-inner-spin-button]:appearance-none" 
                      placeholder="120" 
                    />
                  </div>
                </div>

                {/* Buttons */}
                <div className="flex gap-3 pt-4">
                  <button type="submit" disabled={loading} className="flex-1 bg-[#a3e635] border-2 border-black py-4 font-bold disabled:opacity-50 text-lg cursor-pointer hover:-translate-y-0.5 transition-all" style={{ boxShadow: '4px 4px 0px 0px black' }}>
                    {loading ? '⏳ Memproses...' : '🔍 Prediksi'}
                  </button>
                  <button type="button" onClick={resetForm} className="flex-1 bg-white border-2 border-black py-4 font-bold text-lg cursor-pointer hover:-translate-y-0.5 transition-all" style={{ boxShadow: '4px 4px 0px 0px black' }}>
                    🔄 Reset
                  </button>
                </div>
              </form>
            </div>
          </div>

          {/* Right Column - Results & Info */}
          <div className="space-y-6">
            <div>
              <h3 className="text-xl font-black mb-4 flex items-center gap-2">
                <span>📊</span> Hasil Prediksi
              </h3>
              
              {error && (
                <div className="bg-red-50 border-2 border-red-500 p-6" style={{ boxShadow: '4px 4px 0px 0px black' }}>
                  <div className="text-red-600 font-bold mb-2 flex items-center gap-2">
                    <span className="text-2xl">⚠️</span> Error
                  </div>
                  <p className="text-sm">{error}</p>
                </div>
              )}

              {result && (
                <div className="space-y-4">
                  <div className="bg-white border-4 border-black p-6 text-center" style={{ boxShadow: '6px 6px 0px 0px black' }}>
                    <div className="text-sm font-bold uppercase tracking-wider text-gray-500 mb-2">Status Prediksi</div>
                    <div className={`text-5xl md:text-6xl font-black ${result.diabetes === 1 ? 'text-red-600' : 'text-green-600'}`}>{result.status}</div>
                    <div className="mt-3 text-sm font-medium">Probabilitas: <span className="font-black text-xl">{result.probability}%</span></div>
                  </div>

                  <div className="bg-white border-2 border-black p-6" style={{ boxShadow: '4px 4px 0px 0px black' }}>
                    <div className="flex items-center justify-between mb-3">
                      <span className="font-bold">Level Risiko</span>
                      <span className={`px-3 py-1 font-bold text-sm border-2 border-black ${result.risk_level === 'Tinggi' ? 'bg-red-500 text-white' : result.risk_level === 'Sedang' ? 'bg-yellow-500 text-black' : 'bg-green-500 text-white'}`}>
                        {result.risk_level}
                      </span>
                    </div>
                    <div className="w-full bg-gray-200 h-3 border border-black">
                      <div className={`h-full transition-all duration-500 ${result.risk_level === 'Tinggi' ? 'bg-red-500' : result.risk_level === 'Sedang' ? 'bg-yellow-500' : 'bg-green-500'}`} style={{ width: `${result.probability}%` }} />
                    </div>
                  </div>

                  <div className="bg-[#a3e635] bg-opacity-20 border-2 border-black p-6" style={{ boxShadow: '4px 4px 0px 0px black' }}>
                    <p className="font-medium text-center">{result.message}</p>
                  </div>

                  <div className="flex gap-3">
                    <button onClick={() => setActiveTab('form')} className="flex-1 bg-white border-2 border-black py-3 font-bold cursor-pointer hover:-translate-y-0.5 transition-all" style={{ boxShadow: '4px 4px 0px 0px black' }}>
                      📝 Prediksi Lagi
                    </button>
                    <button onClick={resetForm} className="flex-1 bg-black text-white border-2 border-black py-3 font-bold cursor-pointer hover:-translate-y-0.5 transition-all" style={{ boxShadow: '4px 4px 0px 0px black' }}>
                      🔄 Reset Semua
                    </button>
                  </div>
                </div>
              )}
            </div>
            
            <div>
              <h3 className="text-xl font-black mb-4 flex items-center gap-2">
                <span>ℹ️</span> Informasi Model
              </h3>
              
              <div className="space-y-4">
                <div className="bg-white border-2 border-black p-6" style={{ boxShadow: '4px 4px 0px 0px black' }}>
                  <div className="flex items-center gap-3 mb-4">
                    <div className="w-12 h-12 bg-[#c084fc] border-2 border-black rotate-6" style={{ boxShadow: '3px 3px 0px 0px black' }}></div>
                    <div>
                      <h3 className="font-black text-lg">Tentang Model</h3>
                      <p className="text-xs text-gray-500">Support Vector Machine</p>
                    </div>
                  </div>
                  <p className="text-sm leading-relaxed">
                    Model ini menggunakan algoritma <strong className="bg-[#a3e635] px-1">SVM (Support Vector Machine)</strong> 
                    yang dilatih dengan data pasien diabetes untuk memprediksi risiko diabetes berdasarkan faktor kesehatan.
                  </p>
                </div>

                <div className="bg-white border-2 border-black p-6" style={{ boxShadow: '4px 4px 0px 0px black' }}>
                  <h3 className="font-bold mb-3 flex items-center gap-2">📊 Faktor yang Dinilai</h3>
                  <div className="grid grid-cols-2 gap-2 text-sm">
                    <div>👤 Usia</div><div>⚖️ BMI</div><div>❤️ Hipertensi</div><div>🫀 Penyakit Jantung</div>
                    <div>🚬 Riwayat Merokok</div><div>🩸 Kadar HbA1c</div><div>💉 Gula Darah</div><div>👤 Gender</div>
                  </div>
                </div>

                <div className="bg-black text-white p-6" style={{ boxShadow: '4px 4px 0px 0px black' }}>
                  <h3 className="font-bold mb-2">⚠️ Disclaimer</h3>
                  <p className="text-xs opacity-80 leading-relaxed">
                    Hasil prediksi ini bersifat informatif dan tidak menggantikan diagnosis medis profesional. 
                    Selalu konsultasikan dengan dokter untuk evaluasi kesehatan yang akurat.
                  </p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default App