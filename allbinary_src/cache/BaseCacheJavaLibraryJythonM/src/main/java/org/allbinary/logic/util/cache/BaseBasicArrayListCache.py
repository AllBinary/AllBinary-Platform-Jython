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
# package org.allbinary.logic.util.cache

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class BaseBasicArrayListCache(object):

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.list_ = BasicArrayListD()

    def __init__(self):
        BaseBasicArrayListCache._init_fields(self)
    

    def log(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.jsinterop.annotations.JsMethod import JsMethod
        stringBuffer = StringMaker()
        stringBuffer.append("S: ")
        stringBuffer.appendint(self.list_.size())
        return unicode(stringBuffer)
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsProperty import JsProperty


