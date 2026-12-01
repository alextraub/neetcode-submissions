/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */

class Solution {
    public ListNode mergeTwoLists(ListNode list1, ListNode list2) {
        if (list1 == null) return list2;
        if (list2 == null) return list1;

        ListNode head = new ListNode();
        head.val = Math.min(list1.val, list2.val);

        if (list1.val <= list2.val) {
            head.next = this.mergeTwoLists(list1.next, list2);
        } else {
            head.next = this.mergeTwoLists(list1, list2.next);
        }

        return head;
    }

    public ListNode mergeKLists(ListNode[] lists) {
        ListNode head = null;

        for (int i=0; i<lists.length; ++i) {
            head = this.mergeTwoLists(head, lists[i]);
        }

        return head;
    }
}
