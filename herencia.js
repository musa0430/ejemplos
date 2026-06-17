class Persona {
    constructor(nombre, edad) {
    this.nombre = nombre;
    this.edad = edad;
    }
    mostrarInfo() {
    console.log(`${this.nombre} tiene ${this.edad} años`);
    }
}
class Empleado extends Persona {
    constructor(nombre, edad, puesto) {
    super(nombre, edad);
    this.puesto = puesto;
    }
    mostrarInfo() {
    console.log(`${this.nombre} tiene ${this.edad} años y trabaja como ${this.puesto}`);
    }
}
const empleado1 = new Empleado("Samuel", 18, "Programador");
empleado1.mostrarInfo();