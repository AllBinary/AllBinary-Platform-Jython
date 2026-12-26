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
# package org.allbinary.game.multiplayer.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class MultiplayerBehavior(object):
    NULL_MULTIPLAYER_BEHAVIOR = None
    

    @java_hints(username="str")
    def __init__(self, username):
        pass
    

    def startTick(self):
        pass
    

    def endTick(self):
        pass
    

    def getApproximateElapsed(self):
        return 0
# from org.allbinary.logic.string.StringUtil import StringUtil


def _MultiplayerBehavior_NULL_MULTIPLAYER_BEHAVIOR():
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return MultiplayerBehavior(StringUtil.getInstance().EMPTY_STRING)

lazy_static(MultiplayerBehavior, "NULL_MULTIPLAYER_BEHAVIOR", _MultiplayerBehavior_NULL_MULTIPLAYER_BEHAVIOR)

