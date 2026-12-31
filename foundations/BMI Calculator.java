import java.util.Scanner;
class Main {
    public static void main(String[] args) {
        System.out.println("Enter your Nickname");
        Scanner scan = new Scanner(System.in);
        String Nickname = scan.next();
        System.out.println(Nickname);
        System.out.println("Enter your age");
        int age = scan.nextInt();
        System.out.println(age);
        System.out.println("Enter your weight");
        double weight = scan.nextDouble();
        System.out.println(weight);
        System.out.println("Enter your height in meter");
        double height = scan.nextDouble();
        System.out.println(height);
        double BMI = weight / (height * height);
        System.out.printf("Your BMI is: %.2f\n", BMI);
            if(BMI<=18.5)
            {
                System.out.println("Underweight");
            }
                else if(BMI<=24.9) 
                {
                    System.out.println("Correct/Healthy weight");
                }
            else if(BMI<=29.9)
            {
        System.out.println("Overweight");
            }
            else
            {  
        System.out.println("Obesity");
            } 
            scan.close();
    }
}
