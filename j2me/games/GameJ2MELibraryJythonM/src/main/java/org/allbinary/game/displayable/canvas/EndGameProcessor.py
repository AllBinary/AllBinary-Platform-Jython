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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.canvas.Processor import Processor


@java_inherited_overloads
class EndGameProcessor(Processor):
    def _java_defaults(self):
        vars(self).setdefault("gameStateFactory", None)
        vars(self).setdefault("gameCanvas", None)
        vars(self).setdefault("WAIT", 0)

    def _init_fields(self):
        from ab.org.allbinary.game.state.GameStateFactory import GameStateFactory
        self.gameStateFactory = GameStateFactory.getInstance()
        if "gameCanvas" not in vars(self): self.gameCanvas = None
        self.WAIT = 5000
    

    @java_hints(gameCanvas="AllBinaryGameCanvas")
    def __init__(self, gameCanvas):
        EndGameProcessor._java_defaults(self)
        super(EndGameProcessor, self).__init__()
        EndGameProcessor._init_fields(self)
        self.gameCanvas = gameCanvas
    

    # throws Exception
    def process(self):
        from ab.org.allbinary.game.score.HighScores import HighScores
        from ab.org.allbinary.game.score.HighScoresHelperBase import HighScoresHelperBase
        from ab.org.allbinary.game.score.NullHighScoresSingletonFactory import NullHighScoresSingletonFactory
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        if java_predicate(self.gameCanvas, "isHighScoreSubmitted"):
            if self.gameCanvas.getGameStateTimeHelper().isElapsedTNT(self.WAIT):
                if self.gameCanvas.getGameState() is self.gameStateFactory.SHOW_END_RESULT_GAME_STATE:
                    highScoresBase = self.gameCanvas.highScoresHelper
                    highScores = highScoresBase.getSelectedHighScores()
                    if highScores is not NullHighScoresSingletonFactory.getInstance():
                        highScoresBase.selectHighScores()
                        self.gameCanvas.getRealHighScoresPaintable().setHighScores(highScores)
                        self.gameCanvas.setGameState(self.gameStateFactory.SHOW_HIGH_SCORE_GAME_STATE)
                        self.gameCanvas.setHighScoresPaintable(self.gameCanvas.getRealHighScoresPaintable())
                elif self.gameCanvas.getGameState() is self.gameStateFactory.SHOW_HIGH_SCORE_GAME_STATE:
                    self.gameCanvas.setGameState(self.gameStateFactory.SHOW_END_RESULT_GAME_STATE)
                    self.gameCanvas.setHighScoresPaintable(NullPaintable.getInstance())
# from org.allbinary.game.score.HighScores import HighScores
# from org.allbinary.game.score.HighScoresHelperBase import HighScoresHelperBase
# from org.allbinary.game.score.NullHighScoresSingletonFactory import NullHighScoresSingletonFactory
# from org.allbinary.game.state.GameStateFactory import GameStateFactory
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable


