import { Util } from "../util.js"
import { Personagem} from "../personagem.js"

export default class Mage extends Personagem {
    
    private _intelecto: number
    private _velocidade: number
    constructor(nome: string) {
        super(nome)
        this._armadura = Util.randomizar(100)
        this._vidaMaxima = Util.randomizar(100)
        this._vidaAtual = 100
        this._intelecto = Util.randomizar(100)
        this._velocidade = Util.randomizar(100)
    }
    public atacar(): string{
        return 'Ataque do Mago'
    }
}