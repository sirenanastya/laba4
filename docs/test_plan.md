# План тестирования geometric_lib

Лабораторная работа №4. Модульные тесты библиотеки площади и периметра. Код фигур в этой работе не изменялся.

## 1. Цели и задачи тестирования

Цель — проверить функции `area` и `perimeter` у круга, квадрата, прямоугольника и треугольника так, как если бы исходный код фигур был недоступен для правок.

Задачи:

- составить модульные тесты на `unittest` для всех четырёх фигур;
- сверить результаты с формулами на обычных числах, нуле, дробях и отрицательных сторонах;
- отдельно подать посторонний ввод и зафиксировать ответ библиотеки;
- проваленный тест не исправлять в коде фигур, а описать в выводах.

## 2. Описание тестируемого продукта

`geometric_lib` — библиотека на Python 3 без сторонних пакетов. У каждой фигуры свой модуль и две функции.

| Модуль | Фигура | Площадь | Периметр |
| --- | --- | --- | --- |
| `circle` | круг | S = πr² | P = 2πr |
| `square` | квадрат | S = a² | P = 4a |
| `rectangle` | прямоугольник | S = ab | P = 2(a + b) |
| `triangle` | треугольник | S = ah / 2 | P = a + b + c |

Площадь треугольника считается по основанию и высоте, периметр — по трём сторонам. Число π берётся из `math.pi`.

По описанию библиотеки ноль, отрицательные числа и посторонние значения не проверяются: они попадают в формулу как есть.

## 3. Область тестирования

В область входят только `area` и `perimeter` модулей `circle`, `square`, `rectangle` и `triangle`.

Проверяются четыре группы данных:

- положительные числа, в том числе примеры из документации;
- ноль как граница;
- дробные стороны;
- отрицательные стороны и строки.

В область не входят интерфейс, скорость, установка пакета и правка исходного кода фигур.

## 4. Стратегия тестирования

Вид тестирования — модульное, чёрный ящик. Ожидаемый результат считается по формуле вручную, а не копируется из тела функции.

Инструмент — стандартный пакет `unittest`. Тесты лежат в классах-наследниках `unittest.TestCase`, имена методов начинаются с `test`. Сравнение чисел — `assertEqual` и `assertAlmostEqual`. Для строки ожидается `TypeError`: длина и площадь должны быть числами, а не текстом.

Файлы:

- `tests/test_figures.py` — числа;
- `tests/test_invalid_input.py` — строки.

Запуск из корня репозитория:

```bash
python -m unittest tests.test_figures -v
python -m unittest tests.test_invalid_input -v
```

## 5. Критерии приемки

Работа принимается, если выполнено всё из списка:

- тестами покрыты все четыре фигуры, и площадь, и периметр;
- исходные файлы `circle.py`, `square.py`, `rectangle.py`, `triangle.py` в этой работе не менялись;
- числовые тесты заканчиваются строкой `OK`;
- тесты со строками, которые не получили `TypeError`, сохранены как провал и разобраны в выводах;
- в истории документации отмечено появление тестов.

Провал теста сам по себе не означает, что тест написан зря и не требует правки библиотеки.

## 6. Ожидаемые результаты

Числовые вызовы должны совпасть с формулой.

| Вызов | Ожидание |
| --- | --- |
| `circle.area(3)` | 28.274333882308138 |
| `circle.area(0)` | 0 |
| `circle.area(1)` | π |
| `circle.area(-3)` | 28.274333882308138 |
| `circle.perimeter(3)` | 18.84955592153876 |
| `circle.perimeter(0)` | 0 |
| `circle.perimeter(1)` | 2π |
| `circle.perimeter(-3)` | −18.84955592153876 |
| `square.area(5)` | 25 |
| `square.area(0)` | 0 |
| `square.area(2.5)` | 6.25 |
| `square.area(-4)` | 16 |
| `square.perimeter(5)` | 20 |
| `square.perimeter(0)` | 0 |
| `square.perimeter(2.5)` | 10 |
| `square.perimeter(-4)` | −16 |
| `rectangle.area(5, 3)` | 15 |
| `rectangle.area(10, 0)` | 0 |
| `rectangle.area(10, 10)` | 100 |
| `rectangle.area(2.5, 4)` | 10 |
| `rectangle.area(-2, 5)` | −10 |
| `rectangle.perimeter(5, 3)` | 16 |
| `rectangle.perimeter(0, 0)` | 0 |
| `rectangle.perimeter(10, 10)` | 40 |
| `rectangle.perimeter(-2, 5)` | 6 |
| `triangle.area(4, 3)` | 6.0 |
| `triangle.area(0, 5)` | 0 |
| `triangle.area(5, 0)` | 0 |
| `triangle.area(2.5, 4)` | 5.0 |
| `triangle.area(4, -3)` | −6.0 |
| `triangle.perimeter(3, 4, 5)` | 12 |
| `triangle.perimeter(0, 0, 0)` | 0 |
| `triangle.perimeter(1.5, 2.5, 3)` | 7.0 |
| `triangle.perimeter(-1, 2, 3)` | 4 |

Для строк `circle.area("a")`, `circle.perimeter("a")`, `square.area("a")`, `square.perimeter("ab")`, `rectangle.area("ab", 3)`, `rectangle.perimeter("a", "b")`, `triangle.area("a", 2)`, `triangle.perimeter("a", "b", "c")` ожидается `TypeError`.

По описанию продукта посторонние значения не проверяются, поэтому часть этих тестов может упасть. Такой исход допустим.

## 7. Актуальные результаты тестирования

Команда:

```bash
python -m unittest tests.test_figures -v
```

Все 34 теста прошли. Итог запуска:

```text
Ran 34 tests in 0.001s

OK
```

Каждый метод в подробном режиме отмечен `ok`: восемь у круга, девять у прямоугольника, восемь у квадрата, девять у треугольника. Примеры из документации совпали: площадь круга радиуса 3, квадрат со стороной 5, прямоугольник 5×3, треугольник 4 и 3, периметр 3+4+5.

Команда:

```bash
python -m unittest tests.test_invalid_input -v
```

```text
test_area_text (tests.test_invalid_input.CircleInvalidInputTest.test_area_text) ... ok
test_perimeter_text (tests.test_invalid_input.CircleInvalidInputTest.test_perimeter_text) ... ok
test_area_text (tests.test_invalid_input.RectangleInvalidInputTest.test_area_text) ... FAIL
test_perimeter_text (tests.test_invalid_input.RectangleInvalidInputTest.test_perimeter_text) ... FAIL
test_area_text (tests.test_invalid_input.SquareInvalidInputTest.test_area_text) ... ok
test_perimeter_text (tests.test_invalid_input.SquareInvalidInputTest.test_perimeter_text) ... FAIL
test_area_text (tests.test_invalid_input.TriangleInvalidInputTest.test_area_text) ... ok
test_perimeter_text (tests.test_invalid_input.TriangleInvalidInputTest.test_perimeter_text) ... FAIL

======================================================================
FAIL: test_area_text (tests.test_invalid_input.RectangleInvalidInputTest.test_area_text)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Sirena\Desktop\1\geometric_lib\tests\test_invalid_input.py", line 31, in test_area_text
    with self.assertRaises(TypeError):
AssertionError: TypeError not raised

======================================================================
FAIL: test_perimeter_text (tests.test_invalid_input.RectangleInvalidInputTest.test_perimeter_text)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Sirena\Desktop\1\geometric_lib\tests\test_invalid_input.py", line 35, in test_perimeter_text
    with self.assertRaises(TypeError):
AssertionError: TypeError not raised

======================================================================
FAIL: test_perimeter_text (tests.test_invalid_input.SquareInvalidInputTest.test_perimeter_text)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Sirena\Desktop\1\geometric_lib\tests\test_invalid_input.py", line 25, in test_perimeter_text
    with self.assertRaises(TypeError):
AssertionError: TypeError not raised

======================================================================
FAIL: test_perimeter_text (tests.test_invalid_input.TriangleInvalidInputTest.test_perimeter_text)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Sirena\Desktop\1\geometric_lib\tests\test_invalid_input.py", line 45, in test_perimeter_text
    with self.assertRaises(TypeError):
AssertionError: TypeError not raised

----------------------------------------------------------------------
Ran 8 tests in 0.001s

FAILED (failures=4)
```

Фактические возвраты там, где исключения не было:

| Вызов | Факт |
| --- | --- |
| `square.perimeter("ab")` | `"abababab"` |
| `rectangle.area("ab", 3)` | `"ababab"` |
| `rectangle.perimeter("a", "b")` | `"abab"` |
| `triangle.perimeter("a", "b", "c")` | `"abc"` |

Круг на строке и `square.area("a")`, `triangle.area("a", 2)` исключение всё же выбрасывают: эти четыре теста прошли.

## 8. Выводы из результатов тестирования

На числах формулы реализованы верно. Совпали примеры из документации, ноль, дроби и отрицательные аргументы. Отрицательная сторона не отвергается: `square.perimeter(-4)` возвращает −16, `circle.perimeter(-3)` — отрицательную длину. Для фигуры такой результат бессмыслен, но он прямо следует из описания: отрицательные числа библиотека не проверяет. Код фигур из-за этого не менялся.

Провал четырёх тестов на строках — тоже результат. `square.perimeter`, `rectangle.area`, `rectangle.perimeter` и `triangle.perimeter` не сообщают об ошибке, а возвращают строку: срабатывает повторение или склейка строк в Python. Ожидание этих тестов (исключение `TypeError`) с поведением продукта не совпало. Это согласуется с фразой документации, что посторонние значения не проверяются, и показывает конкретное следствие: вместо числа вызывающий код может получить текст.

Итог приёмки: числовой набор — `OK`, 34 теста. Набор на посторонний ввод — `FAILED`, 4 падения из 8. Исходный код фигур не изменялся. Для сдачи достаточно выложить тесты в репозиторий и оставить оба результата в отчёте.
