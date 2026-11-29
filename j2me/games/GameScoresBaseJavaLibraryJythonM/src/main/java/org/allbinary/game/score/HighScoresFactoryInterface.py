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



# Java interface
class HighScoresFactoryInterface(object):
    

    def fetchHighScores(self, gameInfo, highScoresResultsListener):
        from ab.org.allbinary.game.GameInfo import GameInfo
        raise NotImplementedError()
    

    def fetchHighScoresPreload(self, gameInfo, highScoresResultsListener, preload):
        from ab.org.allbinary.game.GameInfo import GameInfo
        raise NotImplementedError()
    

    def createHighScoresHelper(self):
        raise NotImplementedError()
# from org.allbinary.game.GameInfo import GameInfo


