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
# package org.allbinary.data

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class CamelCaseUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.commonSeps = CommonSeps.getInstance()

    def __init__(self):
        CamelCaseUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return CamelCaseUtil.instance
    

    # throws Exception
    def getAsCamelCase(self, string, stringBuilder):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.string.tokens.Tokenizer import Tokenizer
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        stringValidationUtil = StringValidationUtil.getInstance()
        stringBuilder.delete(0, stringBuilder.length())
        list_ = BasicArrayListD()
        tokenizer = Tokenizer(self.commonSeps.UNDERSCORE)
        tokenizer.getTokensFromString(string, list_)
        size = list_.size()
        word = None
        for i in range(0, size):
            word = list_.get(i)
            word = (word if stringValidationUtil.isEmpty(word) else unicode(StringMaker().appendchar(word[0].upper()).append(word[1:].lower())))
            stringBuilder.append(word)
        return unicode(stringBuilder)
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.string.tokens.Tokenizer import Tokenizer
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _CamelCaseUtil_instance():
    return CamelCaseUtil()

lazy_static(CamelCaseUtil, "instance", _CamelCaseUtil_instance)

