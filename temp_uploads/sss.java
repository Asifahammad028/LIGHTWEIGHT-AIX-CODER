```java
import java.util.*;
public class PrimeNumbers {
    // Function to check if a number is prime or not
    public static boolean isPrime(int num) {
        if (num <= 1) return false;
        else if (num == 2 || num == 3) return true;

        for (int i = 2; i < Math.sqrt(num); i++) {
            // Checking divisibility by any number less than the square root of 'num'
            if (num % i == 0)
                return false;
        }

        return true;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.println("Enter a number to find prime numbers below it:");
        int num = sc.nextInt(); // Taking input from user 

        for (int i=2;i<num ; i++ ) {
            if (isPrime(i))
                System.out.println(i);
        }
    }
}
```
This program finds and prints all prime numbers below the given number taken as input from user in Java 8 or higher using a simple for loop, `for` statement with an initialization expression (`int i = 2`), a condition to check if we have reached our end criteria (i.e., num), updating of expressions each iteration by incrementing 'i' after every successful print operation and finally the printing action itself `(System.out.println(i));`. The function `isPrime` is used as an auxiliary method for determining whether a number i or not prime, which reduces code duplication while making sure we are checking divisibility by all numbers up to its square root instead of num, thus optimizing the process with O(√n) time complexity. It first handles edge cases where 'num' is less than 2 and equals either two or three (the only even prime number), then iterates through each integer from 2 till sqrt(num). In every iteration if `num` is divisible by any of the numbers, it returns false indicating that num isn't a prime. If no factor found in between, finally returning true which implies 'num' to be a Prime Number and printing out i on console.