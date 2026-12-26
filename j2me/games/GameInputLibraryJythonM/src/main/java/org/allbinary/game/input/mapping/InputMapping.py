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
# package org.allbinary.game.input.mapping

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class InputMapping(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.StdUtil import StdUtil
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.hashtable = StdUtil.getInstance().createHashtable()
        self.mappedList = BasicArrayListD()
    

    def __init__(self):
        InputMapping._init_fields(self)
    

    def getTotalMapped(self):
        return self.hashtable.size()
    

    def isDefaultNew(self):
        return False
    

    def getDefault(self):
        from ab.org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
        return InputToGameKeyMapping.getNullInstance()
    

    def removeAll(self):
        self.hashtable.clear()
        self.mappedList.clear()
    

    @java_hints(input="Input", mappedToInput="Input")
    def remove(self, input, mappedToInput):
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        stringBuffer = StringMaker()
        stringUtil = StringUtil.getInstance()
        stringBuffer.append(CommonLabels.getInstance().START_LABEL)
        stringBuffer.append(stringUtil.toString(input))
        stringBuffer.append(" == ")
        stringBuffer.append(stringUtil.toString(mappedToInput))
        self.logUtil.putF(unicode(stringBuffer), self, "InputMapping::remove")
        list_ = self.getMappedInput(input)
        if list_.contains(mappedToInput):
            list_.remove(mappedToInput)
            self.mappedList.remove(mappedToInput)
            stringBuffer.delete(0, stringBuffer.length())
            stringBuffer.append("Removed: ")
            stringBuffer.append(stringUtil.toString(input))
            stringBuffer.append(" == ")
            stringBuffer.append(stringUtil.toString(mappedToInput))
            self.logUtil.putF(unicode(stringBuffer), self, "InputMapping::remove")
        else:
            stringBuffer.delete(0, stringBuffer.length())
            stringBuffer.append("Not Deleted: ")
            stringBuffer.append(stringUtil.toString(input))
            stringBuffer.append(" == ")
            stringBuffer.append(stringUtil.toString(mappedToInput))
            self.logUtil.putF(unicode(stringBuffer), self, "InputMapping::remove")
    

    # throws Exception
    @java_hints(inputToGameKeyMapping="InputToGameKeyMapping")
    def addMapping(self, inputToGameKeyMapping):
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    @java_hints(input="Input", mappedToInput="Input")
    def add(self, input, mappedToInput):
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        list_ = self.getMappedInput(input)
        if not (list_.contains(mappedToInput)):
            list_.add(mappedToInput)
            self.mappedList.add(mappedToInput)
    

    @java_hints(input="Input")
    def isMapped(self, input):
        from ab.org.allbinary.game.input.Input import Input
        return self.mappedList.contains(input)
    

    @java_hints(id="Input")
    def getMappedInput(self, id):
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        mappingInputCanBeNullList = self.hashtable.get(id)
        if mappingInputCanBeNullList is None:
            list_ = BasicArrayListD()
            self.hashtable.put(id, list_)
            return list_
        return mappingInputCanBeNullList
    

    def getHashtable(self):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        return self.hashtable
# from org.allbinary.game.input.Input import Input
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.ABHashtable import ABHashtable


