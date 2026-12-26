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
from ab.org.allbinary.game.identification.GroupInterface import GroupInterface


class Group(GroupInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.name = StringUtil.getInstance().EMPTY_STRING
        if "teamId" not in vars(self): self.teamId = 0
        self.string = StringUtil.getInstance().EMPTY_STRING
    

    @java_hints(teamName="str", teamId="int")
    def __init__(self, teamName, teamId):
        Group._init_fields(self)
        self.teamId = teamId
        self.setName(teamName)
    

    def getGroupName(self):
        return self.name
    

    @java_hints(name="str")
    def setName(self, name):
        from ab.org.allbinary.game.identification.GroupCommonFactory import GroupCommonFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.name = name
        groupCommonFactory = GroupCommonFactory.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append(groupCommonFactory.GROUP_NAME_LABEL)
        stringBuffer.append(self.name)
        stringBuffer.append(groupCommonFactory.ID_LABEL)
        stringBuffer.appendshort(self.teamId)
        self.string = unicode(stringBuffer)
    

    def getGroupId(self):
        return self.teamId
    

    def toString(self):
        return self.string

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil


