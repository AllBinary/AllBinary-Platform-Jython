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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class GroupFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.logUtil = LogUtil.getInstance()
        self.NULL_GROUP_ARRAY = [None] * (0)
        self.list_ = BasicArrayListD()
        self.index = 0

    def __init__(self):
        GroupFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GroupFactory.instance
    

    def getNextGroup(self):
        group = self.list_.objectArray[self.index]
        self.index += 1
        return group
    

    def getNextGroupByName(self, name):
        group = self.getNextGroup()
        group.setName(name)
        return group
    

    def init(self, groups, nameArray):
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringMaker = StringMaker()
        stringUtil = StringUtil.getInstance()
        TEAM = "Team "
        self.list_.clear()
        self.index = 0
        size = self.list_.size()
        name = None
        while size < groups:
            name = stringUtil.EMPTY_STRING
            if size < len(nameArray):
                name = nameArray[size]
            else:
                stringMaker.delete(0, stringMaker.length())
                name = unicode(stringMaker.append(TEAM).appendint(size))
            self.list_.add(Group(name, ((int((size + 3)) + 32768) % 65536 - 32768)))
            size += 1
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _GroupFactory_instance():
    return GroupFactory()

lazy_static(GroupFactory, "instance", _GroupFactory_instance)

