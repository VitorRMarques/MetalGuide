export abstract class Personagem {
    protected _nome = ""
    protected _energia = 0
    protected _ataque = 0
    protected _defesa = 0
    protected _vida = 0
    constructor(nome: string)
    {
        this._nome = nome
        this._energia = 50
        this._vida = 100
    }

    public get nome() : string {
        return this._nome
    }

    public set nome(nome: string) {
        this._nome = nome
    }

    public get vida(): number {
        return this._vida
    }

    public set vida(vida: number) {
        this._vida = vida
    }

    public get energia(): number {
        return this._energia
    }

    public set energia(energia:number){
        this._energia = energia
    }

    public get ataque(): number {
        return this._ataque
    }

    public set ataque(ataque: number){
        this._ataque = ataque
    }

    public get defesa(): number {
        return this._defesa
    }

    public set defesa(defesa: number){
        this._defesa = defesa
    }

    status(): string {
        return (
            "Personagem: \n" +
            "\nNome: " + this.nome +
            "\nVida:  " + this.vida +
            "\nEnergia: " + this.energia.toFixed(1) +
            "\nAtaque: " + this.ataque.toFixed(1) +
            "\nDefesa: " + this.defesa.toFixed(1)
        )
    }
    treinarAtaque(): void {
        this.ataque += Math.random() * 7
        this.defesa += Math.random() * 2
        this.energia -= Math.random() * 10
        this.isAlive()
        
    }
    treinarDefesa(): void {
        this.defesa += Math.random() * 7
         this.ataque += Math.random() * 2
        this.energia -= Math.random() * 10
        this.isAlive()
    }
    descansar(tempo: number, s: string): void {
        this.energia += tempo * Math.random() * 10
        if (this.energia > 100) {
            this.energia = 100
        }

    }
    batalhar(): number {
        let desgaste: number = Math.random() * 100
        this.energia -= desgaste
        return this.energia
    }
    isAlive(): boolean {
        return this.energia < 0
    }
    private randomizar(fator: number): number {
        return Math.random() * fator
    }
    public abstract atacar(): string;
    public abstract defender(atacante: Personagem): number;
}




