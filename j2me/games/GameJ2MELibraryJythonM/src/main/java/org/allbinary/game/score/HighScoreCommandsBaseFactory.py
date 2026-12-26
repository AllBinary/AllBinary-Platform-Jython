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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class HighScoreCommandsBaseFactory(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "HIGH_SCORE_COMMANDS" not in vars(self): self.HIGH_SCORE_COMMANDS = None
    

    @java_hints(HIGH_SCORE_COMMANDS="list[Command]")
    def __init__(self, HIGH_SCORE_COMMANDS):
        from ab.javax.microedition.lcdui.Command import Command
        HighScoreCommandsBaseFactory._init_fields(self)
        self.HIGH_SCORE_COMMANDS = HIGH_SCORE_COMMANDS
    

    @java_hints(command="Command")
    def isHighScoreCommand(self, command):
        from ab.javax.microedition.lcdui.Command import Command
        for index in range((_jw if [_jw for _jw in (len(self.HIGH_SCORE_COMMANDS) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            if command is self.HIGH_SCORE_COMMANDS[index]:
                return True
        return False
    

    # throws Exception
    @java_hints(command="Command")
    def getIndex(self, command):
        from ab.javax.microedition.lcdui.Command import Command
        for index in range((_jw if [_jw for _jw in (len(self.HIGH_SCORE_COMMANDS) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            if command is self.HIGH_SCORE_COMMANDS[index]:
                return index
        raise Exception("No Such Command")
# from javax.microedition.lcdui.Command import Command
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


