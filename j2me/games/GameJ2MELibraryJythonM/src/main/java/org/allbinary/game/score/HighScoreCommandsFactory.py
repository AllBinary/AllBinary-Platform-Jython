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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.score.HighScoreCommandsBaseFactory import HighScoreCommandsBaseFactory


@java_inherited_overloads
class HighScoreCommandsFactory(HighScoreCommandsBaseFactory):
    instance = None
    

    @staticmethod
    def getInstance():
        return HighScoreCommandsFactory.instance
    

    def __init__(self):
        from ab.org.allbinary.game.score.HighScoreCommands import HighScoreCommands
        from ab.org.allbinary.game.score.HighScoreCommands import HighScoreCommands
        from ab.javax.microedition.lcdui.Command import Command
        super(HighScoreCommandsFactory, self).__init__([HighScoreCommands.getInstance().PERSONAL, HighScoreCommands.getInstance().WORLD])
# from javax.microedition.lcdui.Command import Command


def _HighScoreCommandsFactory_instance():
    return HighScoreCommandsFactory()

lazy_static(HighScoreCommandsFactory, "instance", _HighScoreCommandsFactory_instance)

