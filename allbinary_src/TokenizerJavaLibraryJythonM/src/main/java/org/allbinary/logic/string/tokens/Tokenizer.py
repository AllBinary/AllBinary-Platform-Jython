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
# package org.allbinary.logic.string.tokens

from __future__ import absolute_import, division, print_function, unicode_literals



class Tokenizer(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        if "sep" not in vars(self): self.sep = None
        self.endSep = StringUtil.getInstance().EMPTY_STRING
    

    def __init__(self, sep):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        Tokenizer._init_fields(self)
        if TsUtil.getInstance().compareTo(sep, StringUtil.getInstance().EMPTY_STRING) == 0:
            raise Exception("Sep provided is not valid")
        self.sep = sep
    

    def setSep(self, sep):
        self.sep = sep
    

    def setEndSep(self, endSep):
        self.endSep = endSep
    

    def getInsideSep(self, string):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        tokenList = BasicArrayListD()
        index = 0
        size = len(string)
        while index < size:
            index = string.find(self.sep, index)
            if index != -1:
                end = string.find(self.endSep, index + len(self.sep))
                if end != -1:
                    tokenList.add(string[index + len(self.sep):end - (len(self.endSep) - 1)])
                    index = end + len(self.endSep)
                else:
                    pass
            else:
                break
        return tokenList
    

    def getTokensFromString(self, string, tokenVector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        index = 0
        end = 0
        while index < len(string):
            end = string.find(self.sep, index)
            if end != -1:
                tokenVector.add(string[index:end])
                index = end + len(self.sep)
            else:
                tokenVector.add(string[index:len(string)])
                break
        return tokenVector
    

    def getTokens(self, stringVector):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        tokenHashtable = StdUtil.getInstance().createHashtable()
        string = StringUtil.getInstance().EMPTY_STRING
        end = 0
        size = stringVector.size()
        for index in range(0, size):
            string = stringVector.objectArray[index]
            end = string.find(self.sep)
            if end >= 0:
                tokenHashtable.put(string[0:end], string[end + 1:len(string)])
        return tokenHashtable
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


