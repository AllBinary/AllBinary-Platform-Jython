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
# package org.allbinary.logic.java.anyType

from __future__ import absolute_import, division, print_function, unicode_literals



class MethodUtil(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    def viewAll(myClass, lineBreak):
        from ab.org.allbinary.logic.java.anyType.ParamsUtil import ParamsUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        method = myClass.getMethods()
        stringBuffer.append("Methods: ")
        stringBuffer.append(lineBreak)
        for index in range(0, len(method)):
            stringBuffer.append(method[index].getReturnType().getName())
            stringBuffer.append(" ")
            stringBuffer.append(method[index].getName())
            stringBuffer.append("(")
            ParamsUtil.viewParams(method[index].getParameterTypes())
            stringBuffer.append(")")
            stringBuffer.append(lineBreak)
        return unicode(stringBuffer)
# from java.lang.reflect.Method import Method
# from org.allbinary.logic.string.StringMaker import StringMaker


