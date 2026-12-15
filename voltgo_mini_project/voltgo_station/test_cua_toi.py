import pytest

from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_empty_errors_and_state():
    queue = LinkedQueue()

    assert queue.is_empty()
    assert queue.size() == 0
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        queue.peek()
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        queue.dequeue()

    assert queue.to_list() == []
    assert queue.roi_hang("missing") is False


def test_queue_removes_only_first_match_and_keeps_tail_valid():
    queue = LinkedQueue()
    for value in ("A", "B", "B"):
        queue.enqueue(value)

    assert queue.roi_hang("B") is True
    assert queue.to_list() == ["A", "B"]
    assert queue.size() == 2

    assert queue.roi_hang("B") is True
    queue.enqueue("C")
    assert [queue.dequeue(), queue.dequeue()] == ["A", "C"]
    assert queue.is_empty()
    assert queue.size() == 0


def test_stack_empty_errors_and_clear():
    stack = LinkedStack()

    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        stack.peek()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        stack.pop()

    stack.push("first")
    stack.push("second")
    assert stack.peek() == "second"
    assert stack.size() == 2

    stack.clear()
    assert stack.is_empty()
    assert stack.size() == 0
    stack.push("after clear")
    assert stack.pop() == "after clear"


def test_calendar_undo_redo_restores_cancelled_position():
    calendar = LichSac()
    for plate in ("A", "B", "C"):
        calendar.dat_lich(plate)
    assert calendar.huy_lich("B") is True
    assert calendar.ds_lich == ["A", "C"]

    assert calendar.hoan_tac() == "B"
    assert calendar.ds_lich == ["A", "B", "C"]
    assert calendar.hoan_tac() == "C"
    assert calendar.ds_lich == ["A", "B"]

    assert calendar.lam_lai() == "C"
    assert calendar.ds_lich == ["A", "B", "C"]
    assert calendar.lam_lai() == "B"
    assert calendar.ds_lich == ["A", "C"]


def test_calendar_rejects_duplicate_without_changing_history():
    calendar = LichSac()
    calendar.dat_lich("A")

    with pytest.raises(ValueError, match="Xe đã có lịch sạc"):
        calendar.dat_lich("A")

    assert calendar.ds_lich == ["A"]
    assert calendar.hoan_tac() == "A"
    assert calendar.ds_lich == []


def test_new_calendar_action_clears_redo_history():
    calendar = LichSac()
    calendar.dat_lich("A")
    assert calendar.hoan_tac() == "A"
    assert calendar.ds_lich == []

    calendar.dat_lich("B")
    assert calendar.lam_lai() is None
    assert calendar.ds_lich == ["B"]


def test_calendar_missing_cancel_and_empty_history_are_noops():
    calendar = LichSac()

    assert calendar.huy_lich("missing") is False
    assert calendar.hoan_tac() is None
    assert calendar.lam_lai() is None
    assert calendar.ds_lich == []
