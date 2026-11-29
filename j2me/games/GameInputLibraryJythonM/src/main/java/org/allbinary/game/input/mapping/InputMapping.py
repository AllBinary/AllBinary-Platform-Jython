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
    def addMapping(self, inputToGameKeyMapping):
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    def add(self, input, mappedToInput):
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        list_ = self.getMappedInput(input)
        if not (list_.contains(mappedToInput)):
            list_.add(mappedToInput)
            self.mappedList.add(mappedToInput)
    

    def isMapped(self, input):
        from ab.org.allbinary.game.input.Input import Input
        return self.mappedList.contains(input)
    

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


