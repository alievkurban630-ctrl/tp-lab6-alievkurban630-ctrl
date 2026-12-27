package main

// Box — обобщённый контейнер для значения.
type Box[T any] struct {
	value T
}

func NewBox[T any](v T) *Box[T] {
	return &Box[T]{value: v}
}

func (b *Box[T]) Get() T {
	return b.value
}

func (b *Box[T]) Set(v T) {
	b.value = v
}

// Map — обобщённая функция (в Go параметры типа на методах не поддерживаются).
func Map[T, U any](b *Box[T], f func(T) U) *Box[U] {
	return &Box[U]{value: f(b.value)}
}

func First[T any](items []T) (T, bool) {
	if len(items) == 0 {
		var zero T
		return zero, false
	}
	return items[0], true
}

func Filter[T any](items []T, pred func(T) bool) []T {
	result := make([]T, 0, len(items))
	for _, item := range items {
		if pred(item) {
			result = append(result, item)
		}
	}
	return result
}

func Reduce[T, U any](items []T, init U, f func(U, T) U) U {
	acc := init
	for _, item := range items {
		acc = f(acc, item)
	}
	return acc
}