# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.logic.communication.sql

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class SqlStrings(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.CREATE_DATABASE = "CREATE DATABASE "
        self.DROP_TABLE = "DROP TABLE "
        self.CREATE_TABLE = "CREATE TABLE "
        self.START = " ("
        self.SELECT = "SELECT "
        self.FROM = " FROM "
        self.SELECT_ALL = "SELECT *"
        self.WHERE = " WHERE "
        self.AND = " AND "
        self.UPDATE = "UPDATE "
        self.SET = " SET "
        self.SELECT_ALL_FROM = (self.SELECT_ALL if self.SELECT_ALL is not None else "null") + (self.FROM if self.FROM is not None else "null")
        self.DELETE = "DELETE"
        self.LIKE_QUOTE = " LIKE \""
        self.INSERT_INTO = "INSERT INTO "
        self.VALUES = " VALUES ('"
        self.ORDER_BY = "ORDER BY"
        self.COUNT = "COUNT("
        self.ASC = "ASC"
        self.DESC = "DESC"
        self.PRIMARY_KEY = "PRIMARY KEY("
        self.END = ") )"
        self.EQUAL_QUOTE = " = \""
        self.CLOSE_QUOTE = CommonSeps.getInstance().QUOTE
        self.EQUAL_QUOTE_NO_SPACE = "=\""
        self.ESCAPE = "\\"
        self.DOUBLE_ESCAPE = "\\\\"
        self.MORE_THAN_QUOTE = " > \""
        self.LESS_THAN_QUOTE = " < \""
        self.SINGLE_QUOTE_COMMA_SEP = "','"
        self.ID = "ID"
        self.SQL_STATEMENT_LABEL = "SQL Statement: "
        self.COLUMN_VALUE = "\nColumn Value: "
        self.CREATE_RETURN = " Created Successfully"
        self.FIELD_VALUE = "\nField Value: "

    def __init__(self):
        SqlStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return SqlStrings.instance
# from org.allbinary.string.CommonSeps import CommonSeps


def _SqlStrings_instance():
    return SqlStrings()

lazy_static(SqlStrings, "instance", _SqlStrings_instance)

