
class LetterStatus:
    SENDED = 'sended','Sended'
    PENDING = 'pending','Pending'
    APPROVED = 'approved','Approved'
    REJECTED = 'rejected','Rejected'
    CHOICES = [
        SENDED,
        PENDING,
        APPROVED,
        REJECTED
    ]

class LetterReviewStatus:
    READT_FOR_SEND = 'ready_for_send','Ready for Send'
    IN_REVIEW = 'in_review','In Review'
    REJECTED = 'rejected','Rejected'
    NEDDS_EDITING = 'needs_editing','Needs Editing'

    CHOICES = [
        READT_FOR_SEND,
        IN_REVIEW,
        REJECTED,
        NEDDS_EDITING
    ]