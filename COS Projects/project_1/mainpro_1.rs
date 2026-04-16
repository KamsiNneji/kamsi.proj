use std::io;

fn main() {
    println!("Temprature Calculation System");

    println!("\nInput temprature(in celcius)");
    Let mut temprature_celcius = String::new();
        io::stdin().read_line(&mut temprature_celcius).expect("Failed to read input");
    Let temprature_celcius:i32 = temprature_celcius.trim().parse().expect("Failed to read input");
    if temprature_celcius < 0 {
        println!("Invalid input for temprature.")
    }
    temprature_farenheit = ((9/5) * temprature_celcius + 32);
    temprature_kelvin = temprature_celcius + 273.15;

    println!("Temprature in celcius is: {}C", temprature_celcius);
    println!("Temprature in farenheit is: {}F", temprature_farenheit);
    println!("Temprature in Kelvin is: {}K", temprature_kelvin);

   if temprature_celcius < 0 {
    println!("Not recommended to go out. Temprature very cold");
   }
   else if temprature_celcius => 0 && temprature_celcius <= 30 {
    println!("You can go out, Temprature is ideal");
   } 
   else if temprature_celcius > 30 {
    println!("Not recommended to go out. Temprature very hot");
   }
}