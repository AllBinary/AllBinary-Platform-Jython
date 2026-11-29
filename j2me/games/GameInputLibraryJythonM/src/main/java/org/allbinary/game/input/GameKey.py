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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.input.Input import Input


@java_inherited_overloads
class GameKey(Input):
    NULL_GAME_KEY = None
    

    def __init__(self, key, name):
        super(GameKey, self).__init__(key, name)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        return unicode(StringMaker().append("GameKey ").append(java_super_call(super(GameKey, self), "toString")))

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil


def _GameKey_NULL_GAME_KEY():
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return GameKey(-1, StringUtil.getInstance().NULL_STRING)

lazy_static(GameKey, "NULL_GAME_KEY", _GameKey_NULL_GAME_KEY)

