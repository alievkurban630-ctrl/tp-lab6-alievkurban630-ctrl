package main

import "fmt"

func main() {
	fmt.Println(processFile("test.txt"))

	result, err := safeCall(-1)
	fmt.Println(result, err)

	r2, err2 := safeCall(5)
	fmt.Println(r2, err2)

	nums := []int{1, 2, 3, 4, 5}
	if v, ok := First(nums); ok {
		fmt.Println("Первый:", v)
	}
	evens := Filter(nums, func(n int) bool { return n%2 == 0 })
	fmt.Println("Чётные:", evens)
	sum := Reduce(nums, 0, func(acc, n int) int { return acc + n })
	fmt.Println("Сумма:", sum)

	b := NewBox(10)
	mapped := Map(b, func(x int) string { return fmt.Sprint(x * 2) })
	fmt.Println(mapped.Get())

	fmt.Println(Sum([]int{1, 2, 3}))
	fmt.Println(Sum([]float64{1.5, 2.5}))
}