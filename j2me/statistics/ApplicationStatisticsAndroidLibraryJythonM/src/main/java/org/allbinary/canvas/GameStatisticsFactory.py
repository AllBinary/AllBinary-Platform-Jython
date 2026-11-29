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
# package org.allbinary.canvas

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.canvas.AndroidGameStatistics import AndroidGameStatistics


#ActualPlatform
@java_inherited_overloads
class GameStatisticsFactory(AndroidGameStatistics):
    SINGLETON = None
    def _java_defaults(self):
        vars(self).setdefault("stringBuffer", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.stringBuffer = StringMaker()

    def __init__(self):
        GameStatisticsFactory._java_defaults(self)
        super(GameStatisticsFactory, self).__init__()
        GameStatisticsFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GameStatisticsFactory.SINGLETON
    

    def add(self, string):
        if self.stringBuffer.length() > 12000:
            self.stringBuffer.delete(0, self.stringBuffer.length())
            self.stringBuffer.append("Old Stats Cleared")
        self.stringBuffer.append(string)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        return unicode(StringMaker().append(java_super_call(super(GameStatisticsFactory, self), "toString")).append(unicode(self.stringBuffer)))

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker


def _GameStatisticsFactory_SINGLETON():
    return GameStatisticsFactory()

lazy_static(GameStatisticsFactory, "SINGLETON", _GameStatisticsFactory_SINGLETON)

