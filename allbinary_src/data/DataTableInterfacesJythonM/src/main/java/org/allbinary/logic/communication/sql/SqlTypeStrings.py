# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.logic.communication.sql

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class SqlTypeStrings(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.CHAR_COLUMN = "VARCHAR"
        self.INT_COLUMN = "VARCHAR"
        self.MAX_SIZE = "(255)"
        self.SIXTY_SIZE = "(60)"
        self.NOT_NULL = "NOT NULL"
        self.ONE_SIZE = "(1)"
        self.TWO_SIZE = "(2)"
        self.THREE_SIZE = "(3)"
        self.SIX_SIZE = "(6)"
        self.ELEVEN_SIZE = "(11)"
        self.TWELVE_SIZE = "(12)"
        self.ONE_KB_CHAR_COLUMN = unicode(StringMaker().append(CommonSeps.getInstance().SPACE).append(self.CHAR_COLUMN).append("(1024)").append(CommonSeps.getInstance().COMMA_SEP))
        self.MAX_CHAR_COLUMN = unicode(StringMaker().append(CommonSeps.getInstance().SPACE).append(self.CHAR_COLUMN).append(self.MAX_SIZE).append(CommonSeps.getInstance().COMMA_SEP))
        self.MAX_CHAR_COLUMN_NOT_NULL = unicode(StringMaker().append(CommonSeps.getInstance().SPACE).append(self.CHAR_COLUMN).append(self.MAX_SIZE).append(CommonSeps.getInstance().SPACE).append(self.NOT_NULL).append(CommonSeps.getInstance().COMMA_SEP))
        self.SIXTY_CHAR_COLUMN_NOT_NULL = unicode(StringMaker().append(CommonSeps.getInstance().SPACE).append(self.CHAR_COLUMN).append(self.SIXTY_SIZE).append(self.NOT_NULL).append(CommonSeps.getInstance().COMMA_SEP))
        self.ONE_CHAR_COLUMN_NOT_NULL = unicode(StringMaker().append(CommonSeps.getInstance().SPACE).append(self.CHAR_COLUMN).append(self.ONE_SIZE).append(self.NOT_NULL).append(CommonSeps.getInstance().COMMA_SEP))
        self.SIX_CHAR_COLUMN_NOT_NULL = unicode(StringMaker().append(CommonSeps.getInstance().SPACE).append(self.CHAR_COLUMN).append(self.SIX_SIZE).append(self.NOT_NULL).append(CommonSeps.getInstance().COMMA_SEP))
        self.TWELVE_CHAR_COLUMN_NOT_NULL = unicode(StringMaker().append(CommonSeps.getInstance().SPACE).append(self.CHAR_COLUMN).append(self.TWELVE_SIZE).append(self.NOT_NULL).append(CommonSeps.getInstance().COMMA_SEP))
        self.TWO_INT_NOT_NULL = " INT(2) NOT NULL, "
        self.THREE_INT_NOT_NULL = " INT(3) NOT NULL, "
        self.FOUR_INT_NOT_NULL = " INT(4) NOT NULL, "
        self.MAX_INT_NOT_NULL = " INT(11) NOT NULL, "
        self.MAX_INT_UNSIGNED = " INT(11) UNSIGNED, "
        self.MAX_INT_UNSIGNED_NOT_NULL = " INT(11) UNSIGNED NOT NULL, "
        self.MAX_BIG_INT_NOT_NULL = " BIGINT(19) NOT NULL, "
        self.MAX_BIG_INT_UNSIGNED = " BIGINT(19) UNSIGNED, "
        self.MAX_BIG_INT_UNSIGNED_NOT_NULL = " BIGINT(19) UNSIGNED NOT NULL, "
        self.MAX_BIG_INT_UNSIGNED_AUTO_INCREMENT_NOT_NULL = " BIGINT(19) UNSIGNED AUTO_INCREMENT NOT NULL,"
        self.LONG_BLOB = " LONGBLOB, "
        self.BLOB = " BLOB, "
        self.BLOB_NOT_NULL = " BLOB NOT NULL, "

    def __init__(self):
        SqlTypeStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return SqlTypeStrings.instance
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


def _SqlTypeStrings_instance():
    return SqlTypeStrings()

lazy_static(SqlTypeStrings, "instance", _SqlTypeStrings_instance)

