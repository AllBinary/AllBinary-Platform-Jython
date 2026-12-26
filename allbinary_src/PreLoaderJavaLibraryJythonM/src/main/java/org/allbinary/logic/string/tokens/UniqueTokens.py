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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int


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
    @java_hints(stringVector="BasicArrayList")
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
                forIndex = 0
                while forIndex < keywordVector.size():
                    cleanString = keywordVector.get(forIndex)
                    cleanString = java_trim(cleanString)
                    if cleanString.find('-') != -1:
                        cleanString = Replace("-", commonSeps.SPACE).all(cleanString)
                    hashSet.add(cleanString)
                    if cleanString.find(' ') != -1:
                        spaceTokenizer = Tokenizer(commonSeps.SPACE)
                        subKeywordVector = spaceTokenizer.getTokensFromString(cleanString, BasicArrayListD())
                        spaceIndex = 0
                        while spaceIndex < subKeywordVector.size():
                            subCleanString = subKeywordVector.get(spaceIndex)
                            if not (self.isSpecialCharacter(subCleanString)) and not (self.numberOnly(subCleanString)):
                                hashSet.add(subCleanString)
                            spaceIndex += 1
                    forIndex += 1
                index = index + 1 if index != 2147483647 else -2147483648
            return hashSet
        except Exception as e:
            raise e
    

    @java_hints(subCleaningString="str")
    def numberOnly(self, subCleaningString):
        try:
            java_parse_int(subCleaningString, 10)
            return True
        except ValueError as e:
            return False
    

    @java_hints(subCleaningString="str")
    def isSpecialCharacter(self, subCleaningString):
        for index in range(0, self.specialCharacters.size()):
            if java_compare_to(subCleaningString, self.specialCharacters.get(index)) == 0:
                return True
        return False
# from java.util.HashSet import HashSet
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.regex.replace.Replace import Replace
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


