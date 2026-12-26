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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int


class Tokenizer(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        if "sep" not in vars(self): self.sep = None
        self.endSep = StringUtil.getInstance().EMPTY_STRING
    

    @java_hints(sep="str")
    def __init__(self, sep):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        Tokenizer._init_fields(self)
        if ((sep > StringUtil.getInstance().EMPTY_STRING) - (sep < StringUtil.getInstance().EMPTY_STRING)) == 0:
            raise Exception("Sep provided is not valid")
        self.sep = sep
    

    @java_hints(sep="str")
    def setSep(self, sep):
        self.sep = sep
    

    @java_hints(endSep="str")
    def setEndSep(self, endSep):
        self.endSep = endSep
    

    @java_hints(string="str")
    def getInsideSep(self, string):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        tokenList = BasicArrayListD()
        index = 0
        size = len(string)
        while index < size:
            index = java_index_of(string, self.sep, index)
            if index != -1:
                end = java_index_of(string, self.endSep, (_jw if [_jw for _jw in (index + len(self.sep),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                if end != -1:
                    tokenList.add(java_substring(string, (_jw if [_jw for _jw in (index + len(self.sep),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (end - (len(self.endSep) - 1),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
                    index = (_jw if [_jw for _jw in (end + len(self.endSep),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                else:
                    pass
            else:
                break
        return tokenList
    

    @java_hints(string="str", tokenVector="BasicArrayList")
    def getTokensFromString(self, string, tokenVector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        index = 0
        end = 0
        while index < len(string):
            end = java_index_of(string, self.sep, index)
            if end != -1:
                tokenVector.add(java_substring(string, index, end))
                index = (_jw if [_jw for _jw in (end + len(self.sep),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            else:
                tokenVector.add(java_substring(string, index, len(string)))
                break
        return tokenVector
    

    @java_hints(stringVector="BasicArrayList")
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
                tokenHashtable.put(java_substring(string, 0, end), java_substring(string, (_jw if [_jw for _jw in (end + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), len(string)))
        return tokenHashtable
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


