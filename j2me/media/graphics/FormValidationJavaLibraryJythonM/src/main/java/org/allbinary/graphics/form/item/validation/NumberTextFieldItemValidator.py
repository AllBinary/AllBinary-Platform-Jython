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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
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
    

    def __init__(self, textFieldItem, maxChars, min, max):
        NumberTextFieldItemValidator._java_defaults(self)
        from ab.org.allbinary.graphics.form.item.ABTextFieldItem import ABTextFieldItem
        super(NumberTextFieldItemValidator, self).__init__()
        NumberTextFieldItemValidator._init_fields(self)
        self.textFieldItem = textFieldItem
        self.min = min
        self.max = max
        self.maxChars = maxChars
    

    def isNumberValid(self, value):
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        return BooleanFactory.getInstance().TRUE
    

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
                int(self.textFieldItem.getString())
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
        name = label[0:len(label) - 2]
        smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
        stringMaker = StringMaker()
        if textLength > 0 and textLength < self.maxChars:
            try:
                number = smallIntegerSingletonFactory.createInstance(int(self.textFieldItem.getString()))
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


