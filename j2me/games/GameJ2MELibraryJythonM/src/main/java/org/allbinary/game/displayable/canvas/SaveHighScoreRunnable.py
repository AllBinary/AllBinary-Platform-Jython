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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals



class SaveHighScoreRunnable(object):

    def _init_fields(self):
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        self.progressCanvas = ProgressCanvasFactory.getInstance()
        if "isLast" not in vars(self): self.isLast = False
        if "textBox" not in vars(self): self.textBox = None
    

    def __init__(self, isLast, textBox):
        from ab.org.allbinary.game.score.displayable.HighScoreTextBox import HighScoreTextBox
        SaveHighScoreRunnable._init_fields(self)
        self.isLast = isLast
        self.textBox = textBox
    

    def run(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        logUtil = LogUtil.getInstance()
        try:
            if self.isLast:
                self.textBox.submit()
            else:
                self.textBox.saveHighScore()
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            logUtil.put(commonStrings.EXCEPTION, self, "run", e)
            self.progressCanvas.end()
# from org.allbinary.game.score.displayable.HighScoreTextBox import HighScoreTextBox
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


