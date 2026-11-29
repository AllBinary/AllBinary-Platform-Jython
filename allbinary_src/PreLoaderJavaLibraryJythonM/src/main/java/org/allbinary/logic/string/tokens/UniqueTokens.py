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
# package org.allbinary.logic.string.tokens

from __future__ import absolute_import, division, print_function, unicode_literals



class UniqueTokens(object):

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.specialCharacters = BasicArrayListD()
    

    def __init__(self):
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        UniqueTokens._init_fields(self)
        self.specialCharacters.add("!")
        self.specialCharacters.add("@")
        self.specialCharacters.add(CommonPhoneStrings.getInstance().POUND)
        self.specialCharacters.add("$")
        self.specialCharacters.add("%")
        self.specialCharacters.add("^")
        self.specialCharacters.add(CommonSeps.getInstance().AMPERSAND)
        self.specialCharacters.add(CommonPhoneStrings.getInstance().STAR)
        self.specialCharacters.add("(")
        self.specialCharacters.add(")")
        self.specialCharacters.add("-")
        self.specialCharacters.add("_")
        self.specialCharacters.add("+")
        self.specialCharacters.add("=")
        self.specialCharacters.add("\\")
        self.specialCharacters.add("|")
        self.specialCharacters.add(AbPathData.getInstance().EXTENSION_SEP)
        self.specialCharacters.add(",")
        self.specialCharacters.add("<")
        self.specialCharacters.add(">")
        self.specialCharacters.add("?")
        self.specialCharacters.add("/")
        self.specialCharacters.add("~")
        self.specialCharacters.add("`")
    

    # throws Exception
    def getWhithoutDashesAndSkipNumberOnlyTokens(self, stringVector):
        from ab.org.allbinary.logic.string.tokens.Tokenizer import Tokenizer
        from ab.org.allbinary.logic.string.tokens.Tokenizer import Tokenizer
        from ab.java.util.HashSet import HashSet
        from ab.org.allbinary.logic.string.regex.replace.Replace import Replace
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        try:
            hashSet = HashSet()
            index = 0
            commonSeps = CommonSeps.getInstance()
            while index < stringVector.size():
                keywords = stringVector.get(index)
                tokenizer = Tokenizer(commonSeps.COMMA)
                keywordVector = tokenizer.getTokensFromString(keywords, BasicArrayListD())
                for forIndex in range(0, keywordVector.size()):
                    cleanString = keywordVector.get(forIndex)
                    cleanString = cleanString.strip()
                    if cleanString.find('-') != -1:
                        cleanString = Replace("-", commonSeps.SPACE).all(cleanString)
                    hashSet.add(cleanString)
                    if cleanString.find(' ') != -1:
                        spaceTokenizer = Tokenizer(commonSeps.SPACE)
                        subKeywordVector = spaceTokenizer.getTokensFromString(cleanString, BasicArrayListD())
                        for spaceIndex in range(0, subKeywordVector.size()):
                            subCleanString = subKeywordVector.get(spaceIndex)
                            if not (self.isSpecialCharacter(subCleanString)) and not (self.numberOnly(subCleanString)):
                                hashSet.add(subCleanString)
                index += 1
            return hashSet
        except Exception as e:
            raise e
    

    def numberOnly(self, subCleaningString):
        try:
            int(subCleaningString)
            return True
        except ValueError as e:
            return False
    

    def isSpecialCharacter(self, subCleaningString):
        for index in range(0, self.specialCharacters.size()):
            if ((subCleaningString > self.specialCharacters.get(index)) - (subCleaningString < self.specialCharacters.get(index))) == 0:
                return True
        return False
# from java.util.HashSet import HashSet
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.regex.replace.Replace import Replace
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


