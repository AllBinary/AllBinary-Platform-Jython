# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.input.Input import Input


@java_inherited_overloads
class AndroidGameKey(Input):
    

    def __init__(self, keyCode, name):
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        super(AndroidGameKey, self).__init__(keyCode, name)
        inputFactory = InputFactory.getInstance()
        inputFactory.inputIntegerArray[self.getId()] = self
    

    def toString(self):
        return "AndroidGameKey: " + java_super_call(super(AndroidGameKey, self), "toString")

    def __str__(self):
        return self.toString()
    

    @staticmethod
    def getString(keyCode):
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        input = InputFactory.getInstance().getInstanceById(keyCode)
        if input is not None:
            return input.getName()
        else:
            return StringUtil.getInstance().EMPTY_STRING
# from org.allbinary.logic.string.StringUtil import StringUtil


