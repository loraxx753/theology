import { BrowserRouter, Navigate, Route, Routes } from 'react-router-dom'
import { Layout } from './components/Layout'
import { Bookshelf } from './pages/Bookshelf'
import { Chapter } from './pages/Chapter'
import { Home } from './pages/Home'
import { SeriesIndex } from './pages/SeriesIndex'

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<Layout />}>
          <Route index element={<Home />} />
          <Route path="series/father-mother-child" element={<SeriesIndex />} />
          <Route path="series/father-mother-child/:slug" element={<Chapter />} />
          <Route path="bookshelf" element={<Bookshelf />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}
