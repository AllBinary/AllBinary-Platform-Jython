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

from ab.org.allbinary.game.score.HighScoresInterface import HighScoresInterface


class HighScores(HighScoresInterface):

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.orderedHighScoresList = BasicArrayListD()
        if "name" not in vars(self): self.name = None
        if "heading" not in vars(self): self.heading = None
        self.columnOneHeading = "Name"
        if "columnTwoHeading" not in vars(self): self.columnTwoHeading = None
    

    def __init__(self, name, heading, columnTwoHeading):
        HighScores._init_fields(self)
        self.name = name
        self.heading = heading
        self.columnTwoHeading = columnTwoHeading
    

    def setList(self, orderedHighScoresList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.orderedHighScoresList = orderedHighScoresList
    

    def getList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.orderedHighScoresList
    

    def getName(self):
        return self.name
    

    def getTotal(self):
        return self.getList().size()
    

    def addHighScore(self, newHighScore):
        self.orderedHighScoresList.add(newHighScore)
    

    def getHeading(self):
        return self.heading
    

    def getColumnOneHeading(self):
        return self.columnOneHeading
    

    def getColumnTwoHeading(self):
        return self.columnTwoHeading
    

    # throws Exception
    def isBestScore(self, newHighScore):
        return False
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        stringBuffer.append("HighScores: ")
        stringBuffer.append(self.heading)
        stringBuffer.append(CommonSeps.getInstance().SPACE)
        stringBuffer.append(CommonLabels.getInstance().TOTAL_LABEL)
        stringBuffer.appendint(self.orderedHighScoresList.size())
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


