import java.util.Scanner;
public class codebasic {
    public static void main(String[] args) {
        Scanner scan = new Scanner(System.in);
        int n = scan.nextInt();
        int[] a = new int[n];
        for(int i=0; i<n; i++){
            a[i]=scan.nextInt();
        }
        System.out.println("The even numbers are:");
        for(int i=0; i<n; i++){
            if(a[i]%2==0){
                System.out.println(a[i]);
                scan.close();
            }
        }
    }
    }

