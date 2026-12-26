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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.game.input.Input import Input


@java_inherited_overloads
class J2MEGameKey(Input):
    

    @java_hints(key="int", keyName="str")
    def __init__(self, key, keyName):
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        super(J2MEGameKey, self).__init__(key, keyName)
        id = self.getId()
        if id >= 0:
            inputFactory = InputFactory.getInstance()
            inputFactory.add(id, self)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        return unicode(StringMaker().append("J2MEGameKey: ").append(java_super_call(super(J2MEGameKey, self), "toString")))

    def __str__(self):
        return self.toString()
    

    @staticmethod
    @java_hints(keyCode="int")
    def getString(keyCode):
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        input = InputFactory.getInstance().getInstanceById(keyCode)
        if input is not None:
            return input.getName()
        else:
            return StringUtil.getInstance().EMPTY_STRING
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil


