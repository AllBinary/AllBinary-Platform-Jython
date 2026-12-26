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
# package org.allbinary.game.score

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class HighScoreCommands(object):
    instance = None

    def _init_fields(self):
        from ab.javax.microedition.lcdui.Command import Command
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.DISPLAY = Command("Scores", StringUtil.getInstance().EMPTY_STRING, Command.SCREEN, 1)
        self.PERSONAL = Command("Personal", StringUtil.getInstance().EMPTY_STRING, Command.SCREEN, 1)
        self.WORLD = Command("World", StringUtil.getInstance().EMPTY_STRING, Command.SCREEN, 1)

    def __init__(self):
        HighScoreCommands._init_fields(self)
    

    @staticmethod
    def getInstance():
        return HighScoreCommands.instance
# from javax.microedition.lcdui.Command import Command
# from org.allbinary.logic.string.StringUtil import StringUtil


def _HighScoreCommands_instance():
    return HighScoreCommands()

lazy_static(HighScoreCommands, "instance", _HighScoreCommands_instance)

