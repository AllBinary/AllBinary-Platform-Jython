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
# package org.allbinary.data.tables

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class TableDataFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        self.INTEGER_MAX_VALUE_STRING = java_str(2147483647)
        self.ZERO_STRING = CommonPhoneStrings.getInstance().ZERO

    def __init__(self):
        TableDataFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return TableDataFactory.instance
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings


def _TableDataFactory_instance():
    return TableDataFactory()

lazy_static(TableDataFactory, "instance", _TableDataFactory_instance)

