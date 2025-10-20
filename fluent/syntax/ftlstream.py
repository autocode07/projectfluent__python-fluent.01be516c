from __future__ import unicode_literals
from .stream import ParserStream
from .errors import ParseError


INLINE_WS = (' ', '\t')
SPECIAL_LINE_START_CHARS = ('}', '.', '[', '*')


class FTLParserStream(ParserStream):
    last_comment_zero_four_syntax = False

    def skip_inline_ws(self):
        """TODO: Implement this function"""
        pass

    def peek_inline_ws(self):
        """TODO: Implement this function"""
        pass

    def skip_blank_lines(self):
        """TODO: Implement this function"""
        pass

    def peek_blank_lines(self):
        """TODO: Implement this function"""
        pass

    def skip_indent(self):
        """TODO: Implement this function"""
        pass

    def expect_char(self, ch):
        """TODO: Implement this function"""
        pass

    def expect_indent(self):
        """TODO: Implement this function"""
        pass

    def take_char_if(self, ch):
        """TODO: Implement this function"""
        pass

    def take_char(self, f):
        """TODO: Implement this function"""
        pass

    def is_char_id_start(self, ch=None):
        """TODO: Implement this function"""
        pass

    def is_entry_id_start(self):
        """TODO: Implement this function"""
        pass

    def is_number_start(self):
        """TODO: Implement this function"""
        pass

    def is_char_pattern_start(self, ch):
        """TODO: Implement this function"""
        pass

    def is_peek_pattern_start(self):
        """TODO: Implement this function"""
        pass

    def is_peek_next_line_zero_four_style_comment(self):
        """TODO: Implement this function"""
        pass

    def is_peek_next_line_comment(self, level=-1):
        """TODO: Implement this function"""
        pass

    def is_peek_next_line_variant_start(self):
        """TODO: Implement this function"""
        pass

    def is_peek_next_line_attribute_start(self):
        """TODO: Implement this function"""
        pass

    def is_peek_next_line_pattern_start(self):
        """TODO: Implement this function"""
        pass

    def skip_to_next_entry_start(self):
        """TODO: Implement this function"""
        pass

    def take_id_start(self, allow_term):
        """TODO: Implement this function"""
        pass

    def take_id_char(self):
        """TODO: Implement this function"""
        pass

    def take_variant_name_char(self):
        """TODO: Implement this function"""
        pass

    def take_digit(self):
        """TODO: Implement this function"""
        pass
_peek()
        return is_digit

    def is_char_pattern_start(self, ch):
        return ch not in SPECIAL_LINE_START_CHARS

    def is_peek_pattern_start(self):
        self.peek_inline_ws()

        if self.current_peek_is('\n'):
            return self.is_peek_next_line_pattern_start()

        is_pattern = self.is_char_pattern_start(self.current_peek())
        self.reset_peek()
        return is_pattern

    def is_peek_next_line_zero_four_style_comment(self):
        if not self.current_peek_is('\n'):
            return False

        self.peek()

        if self.current_peek_is('/'):
            self.peek()
            if self.current_peek_is('/'):
                self.reset_peek()
                return True

        self.reset_peek()
        return False

    # -1 - any
    #  0 - comment
    #  1 - group comment
    #  2 - resource comment
    def is_peek_next_line_comment(self, level=-1):
        """TODO: Implement this function"""
        pass

    def is_peek_next_line_variant_start(self):
        if not self.current_peek_is('\n'):
            return False

        self.peek()

        self.peek_blank_lines()

        ptr = self.get_peek_index()

        self.peek_inline_ws()

        if (self.get_peek_index() - ptr == 0):
            self.reset_peek()
            return False

        if self.current_peek_is('*'):
            self.peek()

        if self.current_peek_is('[') and not self.peek_char_is('['):
            self.reset_peek()
            return True

        self.reset_peek()
        return False

    def is_peek_next_line_attribute_start(self):
        if not self.current_peek_is('\n'):
            return False

        self.peek()

        self.peek_blank_lines()

        ptr = self.get_peek_index()

        self.peek_inline_ws()

        if (self.get_peek_index() - ptr == 0):
            self.reset_peek()
            return False

        if self.current_peek_is('.'):
            self.reset_peek()
            return True

        self.reset_peek()
        return False

    def is_peek_next_line_pattern_start(self):
        if not self.current_peek_is('\n'):
            return False

        self.peek()

        self.peek_blank_lines()

        ptr = self.get_peek_index()

        self.peek_inline_ws()

        if (self.get_peek_index() - ptr == 0):
            self.reset_peek()
            return False

        if not self.is_char_pattern_start(self.current_peek()):
            self.reset_peek()
            return False

        self.reset_peek()
        return True

    def skip_to_next_entry_start(self):
        while self.ch:
            if self.current_is('\n') and not self.peek_char_is('\n'):
                self.next()

                if self.ch is None or \
                   self.is_entry_id_start() or \
                   self.current_is('#') or \
                   (self.current_is('/') and self.peek_char_is('/')) or \
                   (self.current_is('[') and self.peek_char_is('[')):
                    break
            self.next()

    def take_id_start(self, allow_term):
        if allow_term and self.current_is('-'):
            self.next()
            return '-'

        if self.is_char_id_start(self.ch):
            ret = self.ch
            self.next()
            return ret

        allowed_range = 'a-zA-Z-' if allow_term else 'a-zA-Z'
        raise ParseError('E0004', allowed_range)

    def take_id_char(self):
        def closure(ch):
            cc = ord(ch)
            return ((cc >= 97 and cc <= 122) or
                    (cc >= 65 and cc <= 90) or
                    (cc >= 48 and cc <= 57) or
                    cc == 95 or cc == 45)
        return self.take_char(closure)

    def take_variant_name_char(self):
        def closure(ch):
            if ch is None:
                return False
            cc = ord(ch)
            return (cc >= 97 and cc <= 122) or \
                   (cc >= 65 and cc <= 90) or \
                   (cc >= 48 and cc <= 57) or \
                cc == 95 or cc == 45 or cc == 32
        return self.take_char(closure)

    def take_digit(self):
        def closure(ch):
            cc = ord(ch)
            return (cc >= 48 and cc <= 57)
        return self.take_char(closure)
