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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.input.Input import Input


@java_inherited_overloads
class J2MEGameKey(Input):
    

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


