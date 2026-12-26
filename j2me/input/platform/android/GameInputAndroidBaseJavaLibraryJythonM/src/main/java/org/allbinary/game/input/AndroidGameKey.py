# -*- coding: utf-8 -*-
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
class AndroidGameKey(Input):
    

    @java_hints(keyCode="int", name="str")
    def __init__(self, keyCode, name):
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        super(AndroidGameKey, self).__init__(keyCode, name)
        inputFactory = InputFactory.getInstance()
        inputFactory.inputIntegerArray[self.getId()] = self
    

    def toString(self):
        return "AndroidGameKey: " + (_js if [_js for _js in (java_super_call(super(AndroidGameKey, self), "toString"),)][0] is not None else "null")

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
# from org.allbinary.logic.string.StringUtil import StringUtil


