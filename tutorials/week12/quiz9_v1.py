"""CSC110 Fall 2026 Chapter 10 Quiz

Instructions (READ THIS FIRST!)
===============================

This Python file contains instructions for this checkpoint quiz. There is
only one function. The comments in this file contain instructions on how to
complete the function, so please read those comments carefully.

Copyright and Usage Information
===============================

This file is provided solely for the personal and private use of students
taking CSC110 at the University of Toronto St. George campus. All forms of
distribution of this code, whether as given or with any changes, are
expressly prohibited. For more information on copyright for CSC110 materials,
please consult our Course Syllabus.

This file is Copyright (c) 2026 CSC110 Teaching Team
"""

###############################################################################
# Second Element
###############################################################################

# Complete the following function that takes in a Stack object. You should only
# use the public Stack methods as provided in the class: is_empty, push, and
# pop. Do not call any method besides these three. You may also create a new
# Stack if necessary.

# Provided below is the Stack implementation from lecture. DO NOT MODIFY THIS.

from typing import Any


class Stack:
    """A last-in-first-out (LIFO) stack of _items.

    Stores data in first-in, last-out order. When removing an item from the
    stack, the most recently-added item is the one that is removed.

    Instance Attributes:
        - _items: The _items stored in the stack. The end of the list represents
          the top of the stack.

    >>> s = Stack()
    >>> s.is_empty()
    True
    >>> s.push('hello')
    >>> s.is_empty()
    False
    >>> s.push('goodbye')
    >>> s.pop()
    'goodbye'
    """
    _items: list

    def __init__(self) -> None:
        """Initialize a new empty stack.
        """
        self._items = []

    def is_empty(self) -> bool:
        """Return whether this stack contains no _items.
        """
        return self._items == []

    def push(self, item: Any) -> None:
        """Add a new element to the top of this stack.
        """
        self._items.append(item)

    def pop(self) -> Any:
        """Remove and return the element at the top of this stack.

        Preconditions:
            - not self.is_empty()
        """
        return self._items.pop()


def pop_second(stack: Stack) -> Any:
    """
    Remove and return the second item from the top of the stack while preserving
    the order of other elements.

    If the stack has fewer than two elements, this function should not remove
    anything from stack nor change the order of elements, and should return
    None.
    """
    temp_stack = Stack()

    if stack.is_empty():
        return None

    temp_stack.push(stack.pop())

    if stack.is_empty():
        stack.push(temp_stack.pop())
        return None
    else:
        stack.pop()
        stack.push(temp_stack.pop())






if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=True)
