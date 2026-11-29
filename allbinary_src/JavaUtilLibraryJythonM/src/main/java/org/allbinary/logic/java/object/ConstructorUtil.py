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



class ConstructorUtil(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    def viewAll(myClass, lineBreak):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        constructor = myClass.getConstructors()
        stringBuffer.append("Constructors: ")
        stringBuffer.append(lineBreak)
        for index in range(0, len(constructor)):
            stringBuffer.append(ConstructorUtil.view(constructor[index], lineBreak))
        return unicode(stringBuffer)
    

    @staticmethod
    def view(constructor, lineBreak):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        if constructor is not None:
            commonSeps = CommonSeps.getInstance()
            stringBuffer = StringMaker()
            stringBuffer.append(constructor.getName())
            classes = constructor.getParameterTypes()
            for index in range(0, len(classes)):
                stringBuffer.append(commonSeps.SPACE)
                stringBuffer.append(classes[index].getName())
                stringBuffer.append(commonSeps.COLON)
                stringBuffer.appendint(index)
            stringBuffer.append(lineBreak)
            return unicode(stringBuffer)
        else:
            return "Constructor Null"
# from java.lang.reflect.Constructor import Constructor
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


