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
# package org.allbinary.game.ag.life

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.ag.life.LifeInterface import LifeInterface


class Life(LifeInterface):
    NO_LIFE = None

    def _init_fields(self):
        if "lives" not in vars(self): self.lives = 0
        if "startLives" not in vars(self): self.startLives = 0
        if "maxlives" not in vars(self): self.maxlives = 0
    

    @staticmethod
    def createLife():
        try:
            return Life(((int(0) + 32768) % 65536 - 32768), ((int(0) + 32768) % 65536 - 32768))
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            raise RuntimeError()
    

    @java_hints(lives="int", maxlives="int")
    def __init__(self, lives, maxlives):
        Life._init_fields(self)
        self.maxlives = maxlives
        if lives > self.maxlives:
            raise Exception("To Many Lives")
        self.lives = lives
        self.startLives = lives
    

    def get(self):
        return self.lives
    

    @java_hints(lives="int")
    def set(self, lives):
        self.lives = lives
    

    def reset(self):
        self.lives = self.startLives
    

    @java_hints(lives="int")
    def add(self, lives):
        if not (self.reachedLimit()):
            if self.lives + lives <= self.getMaxlives():
                self.lives = ((int((self.lives + lives)) + 32768) % 65536 - 32768)
            else:
                self.lives = self.getMaxlives()
    

    def isAlive(self):
        if self.lives <= 0:
            return False
        else:
            return True
    

    def getMaxlives(self):
        return self.maxlives
    

    def reachedLimit(self):
        if self.lives > self.maxlives or self.lives < 0:
            return True
        else:
            return False
    

    @java_hints(lives="int")
    def deaths(self, lives):
        if not (self.reachedLimit()):
            if self.lives - lives >= 0:
                self.lives = ((int((self.lives - lives)) + 32768) % 65536 - 32768)
            else:
                self.lives = 0
    

    def getStartLives(self):
        return self.startLives
    

    @java_hints(startLives="int")
    def setStartLives(self, startLives):
        self.startLives = startLives


def _Life_NO_LIFE():
    return Life.createLife()

lazy_static(Life, "NO_LIFE", _Life_NO_LIFE)

