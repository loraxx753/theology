import { useEffect, useState } from 'react'

type Props = { text: string; label?: string }

export function ListenButton({ text, label = 'Listen' }: Props) {
  const [speaking, setSpeaking] = useState(false)

  useEffect(() => {
    return () => {
      window.speechSynthesis?.cancel()
    }
  }, [])

  function toggle() {
    if (!window.speechSynthesis) {
      alert('Speech synthesis is not available in this browser.')
      return
    }
    if (speaking) {
      window.speechSynthesis.cancel()
      setSpeaking(false)
      return
    }
    const utter = new SpeechSynthesisUtterance(text.replace(/[#>*`_\[\]]/g, ' '))
    utter.rate = 1
    utter.onend = () => setSpeaking(false)
    utter.onerror = () => setSpeaking(false)
    setSpeaking(true)
    window.speechSynthesis.speak(utter)
  }

  return (
    <button type="button" className="listen" onClick={toggle} aria-pressed={speaking}>
      {speaking ? 'Stop' : label}
    </button>
  )
}
