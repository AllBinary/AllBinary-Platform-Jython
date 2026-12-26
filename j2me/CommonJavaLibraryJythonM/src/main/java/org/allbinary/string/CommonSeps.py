# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2011 AllBinary 
#  
# By agreeing to this license you and any business entity you represent are 
# legally bound to the AllBinary Open License Version 1 legal agreement. 
#  
# You may obtain the AllBinary Open License Version 1 legal agreement from 
# AllBinary or the root directory of AllBinary's AllBinary Platform repository. 
#  
# Created By: Travis Berthelot 
#   
# Generated Code Do Not Modify
# package org.allbinary.string

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CommonSeps(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.NEW_LINE = "\n"
        self.SEMICOLON = ";"
        self.EQUALS = "="
        self.SPACE = " "
        self.COMMA = ","
        self.COLON = ":"
        self.PERIOD = "."
        self.UNDERSCORE = "_"
        self.COLON_SEP = unicode(StringMaker().append(self.COLON).append(self.SPACE))
        self.COMMA_SEP = unicode(StringMaker().append(self.COMMA).append(self.SPACE))
        self.PARENTHESIS_OPEN = "("
        self.PARENTHESIS_CLOSE = ")"
        self.BRACE_OPEN = "{"
        self.BRACE_CLOSE = "}"
        self.BRACKET_OPEN = "["
        self.BRACKET_CLOSE = "]"
        self.DASH = "-"
        self.PERCENT = "%"
        self.AMPERSAND = "&"
        self.FORWARD_SLASH = "/"
        self.BACK_SLASH = "\\"
        self.QUESTION = "?"
        self.QUOTE = "\""
        self.QUOTE_END = "\","
        self.COMMENT = "//"
        self.INDENT = "    "

    def __init__(self):
        CommonSeps._init_fields(self)
    

    @staticmethod
    def getInstance():
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return CommonSeps.instance
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.logic.string.StringMaker import StringMaker
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsProperty import JsProperty


def _CommonSeps_instance():
    return CommonSeps()

lazy_static(CommonSeps, "instance", _CommonSeps_instance)

