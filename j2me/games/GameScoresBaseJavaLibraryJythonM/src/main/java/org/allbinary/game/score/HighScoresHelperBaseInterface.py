# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
from ab.org.allbinary.game.score.HighScoresResultsListener import HighScoresResultsListener


# Java interface
@java_inherited_overloads
class HighScoresHelperBaseInterface(HighScoresResultsListener):
    

    def setSelectedHighScores(self, selectedHighScores):
        raise NotImplementedError()
    

    def getHighScoresArray(self):
        raise NotImplementedError()
    

    def getSelectedHighScores(self):
        raise NotImplementedError()


