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
# package org.allbinary.logic.java.number

from __future__ import absolute_import, division, print_function, unicode_literals



class LongUtil(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    def fillIn(end):
        from ab.org.allbinary.logic.java.number.LongData import LongData
        from ab.org.allbinary.logic.java.number.LongData import LongData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        frameStringBuffer = StringMaker()
        if frameStringBuffer.length() < LongData.MAX_LONG_LENGTH:
            commonPhoneStrings = CommonPhoneStrings.getInstance()
            size = LongData.MAX_LONG_LENGTH - frameStringBuffer.length()
            for index in range(0, size):
                frameStringBuffer.append(commonPhoneStrings.ZERO)
        frameStringBuffer.append(end)
        return unicode(frameStringBuffer)
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings


