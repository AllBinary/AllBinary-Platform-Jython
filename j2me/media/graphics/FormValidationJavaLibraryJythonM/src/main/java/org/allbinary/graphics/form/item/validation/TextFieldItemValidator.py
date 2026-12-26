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
from ab.org.allbinary.logic.control.validate.ValidatorBase import ValidatorBase


@java_inherited_overloads
class TextFieldItemValidator(ValidatorBase):
    def _java_defaults(self):
        vars(self).setdefault("textFieldItem", None)
        vars(self).setdefault("min", 0)
        vars(self).setdefault("max", 0)
        vars(self).setdefault("allowOnEmpty", False)

    def _init_fields(self):
        if "textFieldItem" not in vars(self): self.textFieldItem = None
        if "min" not in vars(self): self.min = 0
        if "max" not in vars(self): self.max = 0
        if "allowOnEmpty" not in vars(self): self.allowOnEmpty = False
    

    @java_hints(textFieldItem="ABTextFieldItem", min="int", max="int", allowOnEmpty="bool")
    def __init__(self, textFieldItem, min, max, allowOnEmpty):
        TextFieldItemValidator._java_defaults(self)
        from ab.org.allbinary.graphics.form.item.ABTextFieldItem import ABTextFieldItem
        super(TextFieldItemValidator, self).__init__()
        TextFieldItemValidator._init_fields(self)
        self.textFieldItem = textFieldItem
        self.min = min
        self.max = max
        self.allowOnEmpty = allowOnEmpty
    

    def isValid(self):
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        booleanFactory = BooleanFactory.getInstance()
        result = booleanFactory.TRUE
        string = self.textFieldItem.getString()
        textLength = len(string)
        if (textLength == 0 and self.allowOnEmpty) or textLength > self.min and textLength < self.max:
            pass
        else:
            if textLength < self.min:
                result = booleanFactory.FALSE
            elif textLength > self.max:
                result = booleanFactory.FALSE
        return result
    

    def toList(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        list_ = BasicArrayListD()
        string = self.textFieldItem.getString()
        textLength = len(string)
        if textLength > self.min and textLength < self.max:
            pass
        else:
            label = self.textFieldItem.getLabel()
            name = java_substring(label, 0, (_jw if [_jw for _jw in (len(label) - 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            if textLength < self.min:
                list_.add(unicode(StringMaker().append(name).append(" is to short")))
            elif textLength > self.max:
                list_.add(unicode(StringMaker().append(name).append(" is to long")))
        return list_
# from org.allbinary.graphics.form.item.ABTextFieldItem import ABTextFieldItem
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


