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
# package org.allbinary.game.identification

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class CompositeGroup(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.logUtil = LogUtil.getInstance()
        if "groupInterface" not in vars(self): self.groupInterface = None
        self.list_ = BasicArrayListD()
    

    @java_hints(groupInterface="Group")
    def __init__(self, groupInterface):
        CompositeGroup._init_fields(self)
        self.groupInterface = groupInterface
    

    def clear(self):
        self.list_.clear()
    

    @java_hints(groupInterface="Group")
    def add(self, groupInterface):
        from ab.org.allbinary.game.identification.GroupCommonFactory import GroupCommonFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        groupCommonFactory = GroupCommonFactory.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append(groupCommonFactory.ADDING_LABEL)
        stringBuffer.append(unicode(groupInterface))
        stringBuffer.append(groupCommonFactory.TO_LABEL)
        stringBuffer.append(StringUtil.getInstance().toString(self.groupInterface))
        self.logUtil.putF(unicode(stringBuffer), self, commonStrings.ADD)
        self.list_.add(groupInterface)
    

    @java_hints(groupInterface="Group")
    def isInGroup(self, groupInterface):
        if self.list_.contains(groupInterface):
            return True
        else:
            return False
    

    def getGroup(self):
        return self.groupInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


