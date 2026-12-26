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
# package org.allbinary.graphics.form.item.validation

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.logic.control.validate.ValidatorBase import ValidatorBase


@java_inherited_overloads
class NumberTextFieldItemValidator(ValidatorBase):
    def _java_defaults(self):
        vars(self).setdefault("textFieldItem", None)
        vars(self).setdefault("min", 0)
        vars(self).setdefault("max", 0)
        vars(self).setdefault("maxChars", 0)

    def _init_fields(self):
        if "textFieldItem" not in vars(self): self.textFieldItem = None
        if "min" not in vars(self): self.min = 0
        if "max" not in vars(self): self.max = 0
        if "maxChars" not in vars(self): self.maxChars = 0
    

    @java_hints(textFieldItem="ABTextFieldItem", maxChars="int", min="int", max="int")
    def __init__(self, textFieldItem, maxChars, min, max):
        NumberTextFieldItemValidator._java_defaults(self)
        from ab.org.allbinary.graphics.form.item.ABTextFieldItem import ABTextFieldItem
        super(NumberTextFieldItemValidator, self).__init__()
        NumberTextFieldItemValidator._init_fields(self)
        self.textFieldItem = textFieldItem
        self.min = min
        self.max = max
        self.maxChars = maxChars
    

    @java_hints(value="int")
    def isNumberValid(self, value):
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        return BooleanFactory.getInstance().TRUE
    

    @java_hints(value="int")
    def toNumberVector(self, value):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        return BasicArrayListD()
    

    def isValid(self):
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        result = BooleanFactory.getInstance().TRUE
        string = self.textFieldItem.getString()
        textLength = len(string)
        if textLength > 0 and textLength < self.maxChars:
            try:
                java_parse_int(self.textFieldItem.getString(), 10)
            except ValueError as e:
                result = BooleanFactory.getInstance().FALSE
        else:
            if textLength < 1:
                result = BooleanFactory.getInstance().FALSE
            elif textLength > self.maxChars:
                result = BooleanFactory.getInstance().FALSE
        return result
    

    def toList(self):
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        list_ = BasicArrayListD()
        string = self.textFieldItem.getString()
        textLength = len(string)
        label = self.textFieldItem.getLabel()
        name = java_substring(label, 0, (_jw if [_jw for _jw in (len(label) - 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
        stringMaker = StringMaker()
        if textLength > 0 and textLength < self.maxChars:
            try:
                number = smallIntegerSingletonFactory.createInstance(java_parse_int(self.textFieldItem.getString(), 10))
                if int(number) > self.min:
                    stringMaker.delete(0, stringMaker.length())
                    list_.add(unicode(stringMaker.append(name).append(" is to small")))
                elif int(number) > self.max:
                    stringMaker.delete(0, stringMaker.length())
                    list_.add(unicode(stringMaker.append(name).append(" is to large")))
            except ValueError as e:
                stringMaker.delete(0, stringMaker.length())
                list_.add(unicode(stringMaker.append(name).append(" is not a number")))
        else:
            if textLength < 1:
                stringMaker.delete(0, stringMaker.length())
                list_.add(unicode(stringMaker.append(name).append(" is to short")))
            elif textLength > self.maxChars:
                stringMaker.delete(0, stringMaker.length())
                list_.add(unicode(stringMaker.append(name).append(" is to long")))
        return list_
# from org.allbinary.graphics.form.item.ABTextFieldItem import ABTextFieldItem
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


