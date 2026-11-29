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
# package org.allbinary.logic.system.security.crypt

from __future__ import absolute_import, division, print_function, unicode_literals



class DatabaseEncoder(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    def encode(value):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            array = value
            stringBuffer = StringMaker()
            for index in range(0, len(array)):
                stringBuffer.append(unicode(int(array[index])))
                if index < len(array) - 1:
                    stringBuffer.append(CommonSeps.getInstance().SPACE)
            return unicode(stringBuffer)
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            PreLogUtil.putOE(commonStrings.EXCEPTION, "DatabaseEncoder", "decode", e)
            return StringUtil.getInstance().EMPTY_STRING
    

    @staticmethod
    def decode(value):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.tokens.Tokenizer import Tokenizer
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        try:
            tokenizer = Tokenizer(CommonSeps.getInstance().SPACE)
            vector = tokenizer.getTokensFromString(value, BasicArrayListD())
            size = vector.size()
            decode = [0] * (size)
            byteOfData = None
            for index in range(0, size):
                byteOfData = vector.objectArray[index]
                decode[index] = Byte.parseByte(byteOfData)
            return decode
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            PreLogUtil.putSE(commonStrings.EXCEPTION, "DatabaseEncoder", "decode", e)
            return NullUtil.getInstance().NULL_BYTE_ARRAY
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.tokens.Tokenizer import Tokenizer
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


