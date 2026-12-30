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
from ab.javax.microedition.rms.RecordComparator import RecordComparator


class ScoreComparator(RecordComparator):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "isHighestBest" not in vars(self): self.isHighestBest = False
    

    @java_hints(isHighestBest="bool")
    def __init__(self, isHighestBest):
        ScoreComparator._init_fields(self)
        self.isHighestBest = isHighestBest
    

    def getBestScore(self):
        return (9223372036854775807 if self.isHighestBest else 0)
    

    @java_hints(recordOne="list[int]", recordTwo="list[int]")
    def compare(self, recordOne, recordTwo):
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.java.io.DataInputStream import DataInputStream
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        byteArrayInputStreamOne = ByteArrayInputStream(recordOne)
        inputStreamOne = DataInputStream(byteArrayInputStreamOne)
        byteArrayInputStreamTwo = ByteArrayInputStream(recordTwo)
        inputStreamTwo = DataInputStream(byteArrayInputStreamTwo)
        scoreOne = 0
        scoreTwo = 0
        try:
            inputStreamOne.readUTF()
            inputStreamTwo.readUTF()
            scoreOne = inputStreamOne.readLong()
            scoreTwo = inputStreamTwo.readLong()
        except EOFException as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, "compare", e)
        except OSError as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, "compare", e)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, "compare", e)
        if self.isHighestBest:
            return self.getHighTooLow(scoreOne, scoreTwo)
        else:
            return self.getLowTooHigh(scoreOne, scoreTwo)
    

    @java_hints(scoreOne="long", scoreTwo="long")
    def getHighTooLow(self, scoreOne, scoreTwo):
        if scoreOne > scoreTwo:
            return RecordComparator.PRECEDES
        elif scoreOne < scoreTwo:
            return RecordComparator.FOLLOWS
        else:
            return RecordComparator.EQUIVALENT
    

    @java_hints(scoreOne="long", scoreTwo="long")
    def getLowTooHigh(self, scoreOne, scoreTwo):
        if scoreOne < scoreTwo:
            return RecordComparator.PRECEDES
        elif scoreOne > scoreTwo:
            return RecordComparator.FOLLOWS
        else:
            return RecordComparator.EQUIVALENT
# from java.io.ByteArrayInputStream import ByteArrayInputStream
# from java.io.DataInputStream import DataInputStream
# from java.io.EOFException import EOFException
# from java.io.IOException import IOException
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


