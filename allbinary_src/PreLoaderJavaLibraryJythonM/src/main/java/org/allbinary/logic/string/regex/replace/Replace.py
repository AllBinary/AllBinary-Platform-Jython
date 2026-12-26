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
# package org.allbinary.logic.string.regex.replace

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int


class Replace(object):

    def _init_fields(self):
        from ab.org.allbinary.J2SEUtil import J2SEUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.j2seUtil = J2SEUtil.getInstance()
        self.REPLACERS_ = "Replacers: "
        self.ALL = "all"
        self.FOUND_KEY = "found key total: "
        if "hashMap" not in vars(self): self.hashMap = None

    def __init__(self, *args):
        if len(args) == 2:
            Replace.__jconstructor2(self, *args)
        elif len(args) == 1:
            Replace._constructor1(self, *args)

    def __jconstructor2(self, *args):
        if True and (args[0] is None or isinstance(args[0], basestring)) and (args[1] is None or isinstance(args[1], basestring)):
            Replace._constructor2_1(self, *args)
        else:
            Replace._constructor2_2(self, *args)
    

    @java_hints(key="str", value="str")
    def _constructor2_1(self, key, value):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        Replace._init_fields(self)
        self.hashMap = StdUtil.getInstance().createHashMap()
        self.hashMap.put([key], [value])
    

    @java_hints(keys="list[str]", values="list[str]")
    def _constructor2_2(self, keys, values):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        Replace._init_fields(self)
        self.hashMap = StdUtil.getInstance().createHashMap()
        self.hashMap.put(keys, values)
    

    @java_hints(hashMap="HashMap")
    def _constructor1(self, hashMap):
        from ab.java.util.HashMap import HashMap
        Replace._init_fields(self)
        self.hashMap = hashMap
    

    @java_hints(replace="str")
    def all(self, replace):
        return self.upTo(replace, -2147483648)
    

    @java_hints(replace="str", total="int")
    def upTo(self, replace, total):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        newStringBuffer = StringMaker()
        totalNumberOfReplaces = 0
        keys = None
        values = None
        keyArray = self.j2seUtil.getHashMapAsArray(self.hashMap)
        size = len(keyArray)
        for index2 in range(0, size):
            keys = keyArray[index2]
            values = self.hashMap.get(keys)
            foundTotal = 0
            index = 0
            nextKey = None
            end = 0
            nextSecondKey = None
            begin2 = 0
            while index < len(replace):
                begin = java_index_of(replace, keys[0], index)
                if begin != -1:
                    foundTotal = foundTotal + 1 if foundTotal != 9223372036854775807 else -9223372036854775808
                    if (foundTotal % 100 if foundTotal >= 0 else -(-foundTotal % 100)) == 0:
                        print((self.FOUND_KEY if self.FOUND_KEY is not None else "null") + unicode(foundTotal))
                    nextKey = keys[0]
                    end = (_jw if [_jw for _jw in (begin + len(nextKey),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    newStringBuffer.delete(0, newStringBuffer.length())
                    newStringBuffer.append(java_substring(replace, 0, begin))
                    newStringBuffer.append(values[0])
                    index = newStringBuffer.length()
                    newStringBuffer.append(java_substring(replace, end, len(replace)))
                    replace = unicode(newStringBuffer)
                    if len(keys) > 1:
                        nextSecondKey = keys[1]
                        begin2 = java_index_of(replace, nextSecondKey, index)
                        if begin2 != -1:
                            end2 = (_jw if [_jw for _jw in (begin2 + len(nextSecondKey),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                            newStringBuffer.delete(0, newStringBuffer.length())
                            newStringBuffer.append(java_substring(replace, 0, begin2))
                            newStringBuffer.append(values[1])
                            index = newStringBuffer.length()
                            newStringBuffer.append(java_substring(replace, end2, len(replace)))
                            replace = unicode(newStringBuffer)
                    totalNumberOfReplaces = totalNumberOfReplaces + 1 if totalNumberOfReplaces != 2147483647 else -2147483648
                    if total != -2147483648 and totalNumberOfReplaces >= total:
                        break
                else:
                    break
        if totalNumberOfReplaces > 0:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().REPLACE):
                self.logUtil.putF("Total Number Of Replaces: " + unicode(totalNumberOfReplaces), self, self.ALL)
        return replace
    

    @java_hints(replace="str")
    def line(self, replace):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        newStringBuffer = StringMaker()
        totalNumberOfReplaces = 0
        key = None
        value = None
        keyArray = self.j2seUtil.getHashMapAsArray(self.hashMap)
        size = len(keyArray)
        for index2 in range(0, size):
            key = keyArray[index2]
            value = self.hashMap.get(key)
            index = 0
            while index < len(replace):
                newStringBuffer.delete(0, newStringBuffer.length())
                begin = java_index_of(replace, key, index)
                if begin != -1:
                    print((self.FOUND_KEY if self.FOUND_KEY is not None else "null"))
                    end = java_index_of(replace, '\n', (_jw if [_jw for _jw in (begin + len(key),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)) + 1
                    if end >= 0:
                        newStringBuffer.append(java_substring(replace, 0, begin))
                        index = newStringBuffer.length()
                        newStringBuffer.append(java_substring(replace, end, len(replace)))
                        replace = unicode(newStringBuffer)
                        totalNumberOfReplaces = totalNumberOfReplaces + 1 if totalNumberOfReplaces != 2147483647 else -2147483648
                else:
                    break
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().REPLACE):
            self.logUtil.putF("Total Number Of Replaces: " + unicode(totalNumberOfReplaces), self, self.ALL)
        return replace
    

    @staticmethod
    @java_hints(args="list[str]")
    def main(args):
        from ab.org.allbinary.globals.AppUrlGlobals import AppUrlGlobals
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        try:
            stringUtil = StringUtil.getInstance()
            appUrlGlobals = AppUrlGlobals()
            appUrlGlobals.setWebappPath("G:/mnt/bc/mydev/work/allbinary_src/ToolsJavaLibrary/tools")
            URLGLOBALS.init(appUrlGlobals)
            testString = "\"super gun\" big tank \"goodgunriflegun"
            replace = Replace("gun", "abcdefghijklmnopqrstuxwxyzabcdefghijklmnopqrstuxwxyz")
            print("Old String: " + (testString if testString is not None else "null"))
            testString = replace.all(testString)
            print("New String: " + (testString if testString is not None else "null"))
            replaceCat = Replace("abcdefghijklmnopqrstuxwxyzabcdefghijklmnopqrstuxwxyz", stringUtil.EMPTY_STRING)
            testString = replaceCat.all(testString)
            print("New String: " + (testString if testString is not None else "null"))
        except Exception as e:
            pass
# from java.util.HashMap import HashMap
# from org.allbinary.J2SEUtil import J2SEUtil
# from org.allbinary.globals.AppUrlGlobals import AppUrlGlobals
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory


