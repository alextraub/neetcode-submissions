interface QueueNode {
    val: number
    prev?: QueueNode
    next?: QueueNode
}

/**
 * Given a node, deletes links to prev and next and reconnects those links to eachother
 */
function ejectNode(node: QueueNode): number {
    if (node.prev) {
        node.prev.next = node.next;
    }

    if (node.next) {
        node.next.prev = node.prev;
    }

    return node.val;
}

class MyDeque {
    private size: number = 0
    private readonly internalHead: QueueNode;
    private readonly internalTail: QueueNode;

    constructor() {
        this.internalHead = { val: -1 };
        this.internalTail = { val: -1 };

        this.internalHead.next = this.internalTail
        this.internalTail.prev = this.internalHead
    }

    /**
     * @return {boolean}
     */
    isEmpty(): boolean {
        return this.size === 0
    }

    private insertFirstNode(value: number): void {
        const newNode: QueueNode = {
            val: value,
            prev: this.internalHead,
            next: this.internalTail,
        }

        this.internalHead.next = newNode;
        this.internalTail.prev = newNode;
    }

    /**
     * @param {number} value
     */
    append(value: number): void {
        if (this.size === 0) {
            this.insertFirstNode(value);
        } else {
            const newNode: QueueNode = {
                val: value,
                prev: this.internalTail.prev,
                next: this.internalTail
            }

            this.internalTail.prev.next = newNode;
            this.internalTail.prev = newNode;
        }

        this.size++;
    }

    /**
     * @param {number} value
     * @return {void}
     */
    appendleft(value: number): void {
        if (this.size === 0) {
            this.insertFirstNode(value);
        } else {
            const newNode: QueueNode = {
                val: value,
                prev: this.internalHead,
                next: this.internalHead.next,
            }

            this.internalHead.next.prev = newNode;
            this.internalHead.next = newNode;
        }


        this.size++;
    }

    /**
     * @return {number}
     */
    pop(): number {
        if (this.size == 0) return -1;

        this.size--;
        return ejectNode(this.internalTail.prev);
    }

    /**
     * @return {number}
     */
    popleft(): number {
        if (this.size == 0) return -1;

        this.size--;
        return ejectNode(this.internalHead.next);
    }
}
