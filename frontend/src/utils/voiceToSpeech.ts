/**
 * Clase para convertir texto a voz usando la API de síntesis de voz del navegador
 */
class TextToSpeech {
    private synthesis: SpeechSynthesis;

    /**
     * Constructor que inicializa la síntesis de voz
     */
    constructor() {
        this.synthesis = window.speechSynthesis;
    }

    /**
     * Método para hablar un texto con opciones personalizables
     * @param text El texto a convertir a voz
     * @param options Opciones como idioma, volumen, velocidad y tono
     */
    public speak(text: string, options?: {
        lang?: string;
        volume?: number;
        rate?: number;
        pitch?: number;
    }): void {
        // Verificar si el navegador soporta la síntesis de voz
        if (!this.synthesis) {
        console.error('Tu navegador no soporta la síntesis de voz.');
        return;
        }

        // Detener cualquier habla en curso
        this.stop();

        // Crear un nuevo utterance
        const utterance = new SpeechSynthesisUtterance(text);

        // Configurar opciones si se proporcionan
        if (options) {
        if (options.lang) utterance.lang = options.lang;
        if (options.volume) utterance.volume = options.volume; // entre 0 y 1
        if (options.rate) utterance.rate = options.rate; // entre 0.1 y 10
        if (options.pitch) utterance.pitch = options.pitch; // entre 0 y 2
        }

        // Hablar el texto
        this.synthesis.speak(utterance);
    }

    // Método para detener la reproducción actual
    public stop(): void {
        if (this.synthesis) {
        this.synthesis.cancel();
        }
    }

    // Método para obtener las voces disponibles
    public getVoices(): SpeechSynthesisVoice[] {
        return this.synthesis.getVoices();
    }

    // Método para esperar a que las voces estén cargadas (puede ser necesario en algunos navegadores)
    public waitForVoices(callback: () => void): void {
        if (this.synthesis.getVoices().length) {
        callback();
        } else {
        this.synthesis.onvoiceschanged = callback;
        }
    }
}

export default TextToSpeech;